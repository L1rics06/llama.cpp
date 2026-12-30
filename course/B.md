# B · 用 C 和 AVX2 计算 Q8 点积

目标是计算一行量化权重与一个量化向量的点积，进而得到矩阵向量乘法 `y = W x`。这是独立的教学实验。上游 [x86 Q8 运算](../ggml/src/ggml-cpu/arch/x86/quants.c)已经有专门的向量路径。此处的基线和优化版都属于课程目录。

## 先读代码

1. [q8.h](simd/q8.h) 对应 [上游 Q8_0](../ggml/src/ggml-common.h#L276-L281) 的 34 字节布局。半精度缩放值占 2 字节，随后是 32 个有符号字节。一行 2048 个值分成 64 块。每块分别算出整数点积，再乘以该块两边的缩放值，最后加到行总和。
2. [loop.c](simd/loop.c) 的 dot32 是标量写法。编译两次，使用相同的优化级别和目标架构。标量版额外关闭循环与 SLP 向量化。另一版保留编译器自动优化。检查汇编时找整数循环里的 imul 和 vpmaddwd。两版都允许 F16C 进行缩放值转换。
3. [avx2.c](simd/avx2.c) 的 pairs16 先读取 16 个字节，用符号扩展得到 16 个 int16。再用 vpmaddwd 逐项相乘，对相邻两个乘积求和，返回 8 个 int32。前后各处理 16 对数据，将两组 8 路结果按位置相加。最坏情况下 32 × 128 × 128 = 524288，int32 容量足够。缩放值开头可能不按向量宽度对齐，因此使用非对齐加载。
4. avx2 每块先将 8 个整数合成一个数。deferred 先缩放每路部分和，保留 8 路浮点累加，行末才横向求和。broadcast 在转换成 float 前把同一个 16 位缩放值复制到各路。four_rows 让四个独立输出共用同一输入块，尾部剩余行使用 broadcast。四行仍然在一个 CPU 线程上计算。

## 复现

在 Windows x64 核心仓库根目录执行。需要支持 AVX2、F16C 的处理器，已配置 Windows SDK 和 MSVC 库的 Clang、lld-link、llvm-objdump，Python 和 NumPy。真实权重测试还需要 A2 的 GGUF 文件及其 Python 依赖。绘图使用 matplotlib。

```powershell
python course/b_simd.py --out ../local/runs/b-first
python course/b_simd.py --out ../local/runs/b-second
python course/b_report.py ../local/runs/b-first ../local/runs/b-second --plot ../local/runs/simd.png
python -m unittest discover -s course -v
```

只跑合成矩阵时，给第一条命令加 `--synthetic-only`，不需要执行第三条基于真实权重的对比命令。只复核已归档的两轮数据时，从核心仓库运行以下命令，无需权重和编译器。

```powershell
$data = "../materials/experiments/2026-12-30-b-simd"
python course/b_report.py "$data/first" "$data/repeat"
```

## 计时和正确性

- [运行脚本](b_simd.py)编译独立翻译单元，关闭浮点乘加融合，不使用链接时优化。[计时入口](simd/run.c)在 C 内重复调用独立函数，避免编译器删除重复计算。每个计时样本包含一次 Python 到 C 的调用。数据生成、读取权重、正确性核对均在计时区间外。
- 仅临时约束本进程的 Windows CPU 亲和性，退出测试后恢复。每组先预热，按试跑耗时动态确定重复数，以约 50 ms 为目标。各版本每轮计 12 次，按平衡顺序交替，每个版本在六个位置上各出现两次。每个样本的每行时间等于经过的纳秒数除以重复数和行数。
- 以 64 位整数验证单组极值、随机值、全零及混合符号。用 float64 分块反量化并直接计算矩阵乘向量，检查逐行绝对误差不超过 `1e-9 + 1e-5 * sum(abs(w[i] * x[i]))`。该容差用于本实验。自动向量化和逐块手写版还要求与标量结果逐元素相等，三种行末归约实现彼此逐元素相等。测试包含不足四行的余数。
- manifest.json 含输入与源文件哈希、缩放误差检查和输出校验和。raw.csv 保留每次计时。summary.csv 报告中位数、均值、样本标准差及相对标量和自动版的倍数。asm 文件来自实测目标文件的反汇编。
