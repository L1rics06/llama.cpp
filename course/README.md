# 本地小模型推理实验

这是课程分支的 Windows CPU 与 CUDA 工具。实验设计、输入来源和记录见[资料仓库](https://github.com/L1rics06/qwen-materials)。保留上游根目录的说明，课程改动集中在此目录。

## 快速核对报告

[六页报告](https://github.com/L1rics06/qwen-materials/blob/main/report/Qwen3.pdf) · [单线程复现实验](B5.md) · [上游 PR #36471](https://github.com/ggml-org/llama.cpp/pull/36471) · [最终代码差异](https://github.com/ggml-org/llama.cpp/pull/36471/files)

把本仓库的 `course/qwen-inference` 分支和资料仓库分别克隆为同级的 `core` 与 `materials`，在二者的父目录执行以下命令。离线复算只用 Python 3.11 以上版本的标准库，无需模型或显卡。

```powershell
python core/course/verify_results.py
```

脚本从归档记录复算线程扫描、设备测速、逐题得分和单线程优化幅度，再对照 WikiText 运行日志及已归档的哈希。重新生成预测文件需按 [B5](B5.md) 下载权重和语料。执行全部单元测试还需要下文的编译环境。

## A1 · 在 CPU 上生成第一句话

已部署的电脑在核心仓库根目录直接运行下面的命令。初次部署先按下节构建，再运行 `python course/a1.py --fetch` 下载并核验模型。再次执行只校验已有文件。

```powershell
python course/a1.py --trace "一个字节等于多少位？请用一句话回答。"
python course/a1.py "用一句话解释什么是缓存。"
python course/read_weights.py 68990
```

单轮、离线、CPU 六线程。每次重新加载模型，最多输入 1536 个 token（含模板），默认生成上限 128，可用 `-n` 调至 256。省略问题会提示输入。没有后台服务，不保存对话。读取权重示例使用仓库的 gguf-py，如缺依赖运行 `python -m pip install ./gguf-py`。

[A1 实验笔记](A1.md)解释文件格式、分词、生成过程和权重的真实取值。完整模型只存放在本机，A1 脚本直接使用官方 Q8_0。后续量化对照实验将单独准备同源输入。

## A2 · 同源权重量化

已完成 FP16、Q8_0 和 Q4_K_M 的转换、逐组编码核对和生成测试。见 [A2 复现步骤](A2.md)。A2 三份 GGUF 都在 `../local/models/a2/`，实验时请明确传入路径，避免混用 A1 下载的官方 Q8。

## A3 · 量化与 CPU 线程数

[A3 实验说明](A3.md)介绍 21 组配置、原始数据检查、内存读取和重排对照。准备好 A2 模型后，在本目录的上一级运行 `python course/a3_report.py --run`。脚本逐组保存 JSON，重新运行时可继续未完成的部分。最终按生成吞吐为每份模型推荐线程数。只分析已归档数据可省略 `--run` 并指定数据目录。

## A4 · 在 NVIDIA 显卡上推理

完成 A2 后，在核心仓库根目录运行 `python course/a4_setup.py`，再运行 `python course/a4_chat.py --stats "一个字节有几位？请用一句话回答。"`。默认使用 Q4_K_M。完整的 CPU 与 CUDA 同版本对照、日志检查和复现方法见 [A4 实验说明](A4.md)。

## A5 · 量化会改变回答吗

用 [A5 复现实验](A5.md)的固定题目比较工具调用、整数计算、逻辑选择和首个分歧 token。已下载资料仓库时，直接用浏览器打开 `../materials/experiments/2026-12-30-a5/quality/explore.html`，无需模型和网络。

## B · 单核 SIMD 实验

[B3 和 llama.cpp 的逐行点积对照](B3.md)使用实际部署的 ggml 回调和同编译器的上游函数，测试四行共享输入绝对值的 AVX2 与 AVX-VNNI 实现。

[B4 整模型对照](B4.md)将四行优化接入可切换的 ggml CPU 后端，核对真实激活下的浮点结果、生成 token 和吞吐。

[B5 上游候选改动](B5.md)独立构建同指令集的基线和候选版，检查后端正确性并复测单线程生成。

先读 [B 实验说明](B.md)。在本机运行 `python course/b_simd.py --out ../local/runs/b-new`，对照普通 C、编译器自动向量化及手写 AVX2 的单核 Q8 矩阵向量乘法。包含实际权重和固定种子的合成输入。无需模型时可追加 `--synthetic-only`。

## 构建与测试

在核心仓库根目录运行。需要 Python 3.11+、Git、CMake 和 Visual Studio 的 C++ 桌面开发工具（含 Windows SDK）。本机使用 VS 2026 和 CMake 4.2。VS 2022 可传入 `-Generator "Visual Studio 17 2022"`，切换生成器需使用新的构建目录。

```powershell
./course/build-cpu.ps1
python -m unittest discover -s course -v
python course/bench.py ../local/models/example.gguf --dry-run
```

构建生成 Release 版 `llama-bench`、`llama-quantize`、`llama-completion`、`llama-tokenize` 和课程示例 `qwen-step`，启用本机 CPU 指令集。设备列表可能为空，CPU 版本无可列出的加速卡。模型尚未下载时，真实推理测试会跳过。

## 性能测量

选定输入后，将示例文件名换成实际的单文件 GGUF。先记录来源、修订号和量化过程，再运行下列命令。

```powershell
python course/bench.py ../local/models/example.gguf
python course/bench.py ../local/models/example.gguf --threads 6 --repeats 5
```

第一条命令完全省略 `-t`，测量当前机器上 llama-bench 的默认配置。第二条只改变线程数。用输出中的 `n_threads` 核对实际取值。

保持上游默认预热，分别测 512 token 提示处理与 128 token 逐步生成。六线程仅为起点。每次运行在 `../local/runs/<UTC时间>/` 留下原始 JSON、标准错误和运行清单。清单记录当前 Git 版本，实际编译版本以原始 JSON 的 `build_commit` 为准。更改代码后先重新构建。记录失败原因，检查本地路径及敏感信息后再归档到资料仓库。

脚本检查两个阶段和每轮吞吐是否齐全。基准解析测试使用合成记录，不代表硬件跑分。真实请求的首字延迟和输出质量需要另测。
