# B5 · 原始 Q8_0 布局的单线程 AVX-VNNI 优化

[上游 PR #36471](https://github.com/ggml-org/llama.cpp/pull/36471) · [候选分支](https://github.com/L1rics06/llama.cpp/tree/perf/q8-single-thread) · [提交记录](../../docs/b5-pr.md) · [复现实验](https://github.com/L1rics06/llama.cpp/blob/81c0f56363f1c3b0ad51e2e47a408af0824e5e3f/course/B5.md) · [全部数据汇总](summary.csv)

## 这次比较的是什么

使用同一台 i7-13650HX、Windows x64、MSVC 19.50 Release 和 A2 的 Qwen3-1.7B Q8_0。上游 [4a1463166](https://github.com/ggml-org/llama.cpp/commit/4a1463166047b40dcb533ef91d66d15a485e9f75) 与 [第二版 df220ea96](https://github.com/L1rics06/llama.cpp/commit/df220ea966548a7b98996cc18a18d3ba45928c21) 均开启 AVX-VNNI。二者仅替换 ggml-cpu.dll。[运行清单](v2/plan.json)记录模型和二进制哈希。

第二版在进入通用分块之前检查是否只有一个 CPU 线程、单个输入向量、连续的 Q8_0 权重行和 F32 输出。符合条件时四行共用输入的绝对值和缩放值。发生 −128 或尾部不足四行时，从当前行开始交还原版函数。保持上游多线程分块和内部循环不变。编译时需 AVX2 与 AVX-VNNI，已有 AVX-VNNI-INT8 的配置保留原路径。

## 第二版结果

吞吐为 token/s 均值 ± 样本标准差，变化按未舍入的速率均值比计算。A 表示上游，B 表示候选版。单线程严格固定逻辑处理器 6，14 线程不绑核，GPU 层数均为零。

| 负载 | 进程顺序 | 每版样本 | 上游 | 第二版 | 变化 |
|---|---|---:|---:|---:|---:|
| [单线程 tg64](v2/) | ABBA | 6 | 10.32 ± 0.10 | 11.30 ± 0.26 | +9.47% |
| [14 线程 tg32](v2/) | ABBA | 4 | 29.97 ± 1.82 | 31.19 ± 0.36 | +4.10% |
| [14 线程 tg32 复测](v2-control/) | BAAB | 4 | 31.08 ± 0.25 | 30.80 ± 0.65 | −0.92% |

单线程结果仅适用于这台机器和模型。14 线程不会执行新函数，两轮方向不同，保留为回归检查，尚无稳定多线程收益的证据。B4 的 12.50% 使用不同指令集基线，不能用来代表这个补丁。

## 为什么有两个提交

[第一版 b48495b1d](https://github.com/L1rics06/llama.cpp/commit/b48495b1ddf3a0d9a7fd6c791d54ec9684f553b4)在多线程共用的内层循环增加分支。[初测](v1/)与[反序 tg64](v1-reverse/)中，单线程分别提高 9.73% 和 11.26%。14 线程 tg32 初测下降 3.49%，[同长度反序](v1-control/)下降 5.76%，另一组 tg64 提高 5.60%。初测期间有后台环境准备工作，无法隔离其影响。为减少共享路径的开销风险，第二版将入口移到分块前。两版结果单独保存。

## 正确性和本机 CI

- [CPU 14/14](cpu.txt) 和 [CUDA 14/14](cuda.txt) 分别通过 test-backend-ops 的 Q8_0 × F32 单列子集，含 20～23 行的四个新用例。CPU 被测后端配置为 1 线程，对照 CPU 参考实现。CUDA 使用 A4 的 b13792 插件和 RTX 4060 Laptop GPU，CUDA 路径本身未改动。[量化测试](quant.txt)退出码 0。
- Clang 提取候选函数后完成 4096 个精确点积与 1120 个 −128 边界校验，共 5216 项。边界测试要求返回 false 且未改写输出，保留原有回调的数值语义。
- 早期 README 两块 64 token 冒烟测试的[基线](v2/ppl-base.txt)与[候选](v2/ppl-patch.txt)均为 6.5397 ± 2.31984。
- WikiText-2 raw v1 前两块，单线程、微批次 1，Qwen3-1.7B Q8_0 的[基线](wiki/base.txt)与[候选](wiki/patch.txt)均为 **12.1440 ± 1.30709**。1,022 个预测位置的压缩文件均为 310,573,572 字节，[SHA-256 相同](wiki/wiki.json)。仅说明样本内在保存精度下吻合。[复现代码及版本](https://github.com/L1rics06/llama.cpp/blob/81c0f56363f1c3b0ad51e2e47a408af0824e5e3f/course/b5_wiki.py)。
- [本机 CI](ci/README.md) 主测试 19/19，CPU 算子 30,503/30,503。整趟最后缺外部 time 命令，恢复环境后单独复跑模型组 5/5。上游结果见 [PR Checks](https://github.com/ggml-org/llama.cpp/pull/36471/checks)。
