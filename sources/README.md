# 代码与输入来源

| 材料 | 版本和出处 | 许可或使用范围 |
| --- | --- | --- |
| llama.cpp | [建仓基点 4ce0974e7](https://github.com/ggml-org/llama.cpp/tree/4ce0974e706b419540b3b3e94d08210963761654) | [MIT](https://github.com/ggml-org/llama.cpp/blob/4ce0974e706b419540b3b3e94d08210963761654/LICENSE)，第三方组件单独核对 |
| A4 官方发行包 | [b13792 Windows CUDA 13.5 x64](https://github.com/ggml-org/llama.cpp/releases/tag/b13792)，2026-12-30 获取。[文件与校验值](../experiments/2026-12-30-a4/plan.json) | llama.cpp 使用 MIT。CUDA Runtime、cuBLAS 等组件适用 [NVIDIA CUDA 条款](https://docs.nvidia.com/cuda/eula/index.html)。只在本地使用，仓库不分发二进制 |
| 测量工具 | [llama-bench 使用说明](https://github.com/ggml-org/llama.cpp/tree/4ce0974e706b419540b3b3e94d08210963761654/tools/llama-bench) | 同上，使用工具内部生成的性能测试输入 |
| A2 高精度权重 | [Qwen/Qwen3-1.7B](https://modelscope.cn/models/Qwen/Qwen3-1.7B)，[逐文件修订号、大小与 SHA-256](https://github.com/L1rics06/llama.cpp/blob/b673025a1/course/a2-source.json) | Apache-2.0，[转换与误差记录](../experiments/2026-12-29-a2/README.md) |
| A1 官方量化模型 | [Qwen/Qwen3-1.7B-GGUF](https://huggingface.co/Qwen/Qwen3-1.7B-GGUF/tree/90862c4b9d2787eaed51d12237eafdfe7c5f6077)，[下载来源与哈希记录](https://github.com/L1rics06/llama.cpp/blob/course/qwen-inference/course/A1.md) | Apache-2.0，Q8_0 用于 CPU 推理演示，后续独立准备同源量化对照 |
| 课程说明 | 选题、评分、双仓库管理截图与报告模板套件 | 教学资料，原件仅本机保存 |
| B 实验矩阵和向量 | A2 本机 Q8_0 的首层查询矩阵，另用 NumPy 2.3.2 生成固定种子的合成权重与激活。[生成与计时代码](https://github.com/L1rics06/llama.cpp/blob/7ed4ffb54ef904df90bd4f2caa3ef7044eb28a67/course/b_simd.py) | 模型沿用 A2 来源。归档仅含清单、实测数据、课程函数反汇编和图，合成输入由代码重建 |
| [A5 题目与答案 v1](../experiments/2026-12-30-a5/quality/cases.json) | 2026-12-30 由 Codex 为项目自编，未引入外部题库。[固定题目、计算表达式和评分规则](https://github.com/L1rics06/llama.cpp/commit/5241b840eb2d317be429c9b71a3ebba3d16c86bc) | 供课程公开复现。工具参数由题面确定，计算题用 Python 算式核对，逻辑题按条件推导。模型回答由本机生成，不执行工具 |

正式实验新增记录时，写明下载 URL、修订号、文件名、字节数、SHA-256、许可证和获取日期。自制量化文件还要写明父文件哈希、转换工具版本、量化命令和参数。自编测试题记录作者、版本、生成和核对方法及可公开范围。

## B5 验证与 CI 输入

2026-12-31，仅本机使用，仓库保留测试结果，不分发原文与权重。模型来自 [llama.cpp CI 脚本](https://github.com/L1rics06/llama.cpp/blob/df220ea966548a7b98996cc18a18d3ba45928c21/ci/run.sh)及配套测试。相关许可据各数据卡记录。

| 输入 | 版本及用途 | 许可 |
|---|---|---|
| [WikiText-2 raw v1](https://huggingface.co/datasets/ggml-org/ci/tree/927b3642933080f1b0e811e2f916e14c292992f9) | wiki.test.raw 前两块，[压缩包和测试文件哈希](../experiments/2026-12-31-b5/wiki/wiki.json) | [Salesforce 原始数据卡](https://huggingface.co/datasets/Salesforce/wikitext)列出 CC BY-SA 3.0 和 GFDL |
| [Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base/tree/da87bfb608c14b7cf20ba1ce41287e8de496c0cd) | 转换和量化测试 | Apache-2.0 |
| [Qwen3-0.6B-GGUF](https://huggingface.co/ggml-org/Qwen3-0.6B-GGUF/tree/afe8ad3577aa22500b3cd1c880f153b3b0e1cae8) | Q8_0 文件，SHA-256 为 361cc68159042c36ebff7715dc5a2e4612153e88f3e9c9c234820849d6dc9e1d | Apache-2.0 |
| [bge-small-en-v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5/tree/5c38ec7c405ec4b44b94cc5a9bb96e735b38267a) | 嵌入测试 | MIT |
| [jina-reranker-v1-tiny-en](https://huggingface.co/jinaai/jina-reranker-v1-tiny-en/tree/aca45de6945b5dc6399abcd2a9c55ded5dc9111f) | 重排测试 | Apache-2.0 |
| [stories15M](https://huggingface.co/ggml-org-dev/stories15M/tree/7ab42450e893fb3e3e2831676418ebf062aa5be6) | 测试依赖 stories15M-q4_0.gguf，上游校验 66967fbece6dbe97886593fdbb73589584927e29119ec31f08090732d1861739 | 镜像元数据未列明许可，不再分发 |
