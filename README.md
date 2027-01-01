# Qwen 小模型的本机推理实验

计算机组成与体系结构课程项目　[六页报告 PDF](report/Qwen3.pdf) · [代码与复现](https://github.com/L1rics06/llama.cpp/tree/course/qwen-inference/course) · [答辩 PPT](slides/Qwen3.pptx) · [上游 PR #36471](https://github.com/ggml-org/llama.cpp/pull/36471)

**单线程 SIMD 优化**　在同一性能核、同一指令集和同一份 Q8_0 权重下，生成吞吐由 10.32 提高到 11.30 token/s，增幅为 9.47%。[WikiText-2 两块对照和本机 CI](experiments/2026-12-31-b5/README.md)附预测记录、测试范围和复跑说明。

**Qwen3-1.7B 在笔记本上能跑多快？** [A3 线程扫描](experiments/2026-12-30-a3/README.md)选择默认 14 线程。[A4 同版本 CPU 与 CUDA 对照](experiments/2026-12-30-a4/README.md)中，Q4_K_M 在 RTX 4060 Laptop GPU 上生成 163.58 token/s，约为同格式 CPU 的 4.46 倍，约为 GPU 上 Q8_0 的 1.53 倍。[A5 检查](experiments/2026-12-30-a5/README.md)中，Q4_K_M 完整答对 12/20 道模拟工具调用，Q8_0 为 13/20。

| 入口 | 内容 |
| --- | --- |
| [核心仓库课程分支](https://github.com/L1rics06/llama.cpp/tree/course/qwen-inference/course) | 构建、测试、实验脚本 |
| [A1 部署与生成记录](https://github.com/L1rics06/llama.cpp/blob/course/qwen-inference/course/A1.md) | 真实分词、量化权重、逐步生成和复现命令 |
| [线程预实验](experiments/2026-12-29-q8-cpu/README.md) · [A2 同源量化](experiments/2026-12-29-a2/README.md) | 起始基线、编码误差和模型大小 |
| [A3 原理](docs/a3-cpu.md) · [实测曲线与原始数据](experiments/2026-12-30-a3/README.md) | 用 C 循环理解线程并行、缓存和内存带宽 |
| [A4 原理](docs/a4-gpu.md) · [后端对照与显存记录](experiments/2026-12-30-a4/README.md) | 从一行点积理解 CUDA 线程、权重复用和逐步生成 |
| [A5 实验与原理](experiments/2026-12-30-a5/README.md) · [离线交互页](experiments/2026-12-30-a5/quality/explore.html) | 打开本地 HTML，查看三种模型在每道题上的输出和候选概率 |
| [B · C 与 AVX2 单核点积实验](experiments/2026-12-30-b-simd/README.md) | 对照编译器自动向量化和四行复用，查看原始计时与反汇编 |
| [B3 · 与 llama.cpp 的 SIMD 对照](experiments/2026-12-30-b3/README.md) | 四行共享输入绝对值，对照同指令集的上游逐行点积 |
| [B4 · 整模型推理优化](experiments/2026-12-31-b4/README.md) | 接入 ggml，核对输出，比较固定性能核和 14 线程下的生成吞吐 |
| [B5 · 上游候选改动](experiments/2026-12-31-b5/README.md) · [PR 流程](docs/b5-pr.md) | 单线程 AVX-VNNI 同配置对照与提交前检查 |
| [交付安排](discussions/003-deadline.md) | 按 1 月 1 日晚倒排实验、复现和报告 |
| [上游 llama.cpp](https://github.com/ggml-org/llama.cpp) | 推理框架、量化工具和基准实现 |
| [当前两阶段计划](discussions/002-plan.md) | 阶段目标、首个实验和验收条件 |
| [第一次选题讨论](discussions/001-topic.md) | 早期备选方案，后续安排以两阶段计划为准 |
| [从 Agent 到 CPU](docs/inference.md) | 推理分阶段、量化和内存带宽 |
| [实验设计](experiments/README.md) · [环境](experiments/environment.md) | 基线、指标、复现条件 |
| [来源记录](sources/README.md) · [报告及生成方法](report/README.md) · [答辩](slides/README.md) | 来源、许可、报告与演示 |

## 在 Windows 打开项目

从空目录开始，已搭好工作区的电脑可以直接打开 `qwen.code-workspace`。

```powershell
git clone -b course/qwen-inference https://github.com/L1rics06/llama.cpp.git core
git -C core remote add upstream https://github.com/ggml-org/llama.cpp.git
git clone https://github.com/L1rics06/qwen-materials.git materials
New-Item -ItemType Directory -Force -Path local/models,local/runs,local/course
python core/course/verify_results.py
code materials/qwen.code-workspace
```

其中 `verify_results.py` 从原始记录复算主要结果。使用 Python 3.11 以上版本即可，无需下载模型。

两个仓库分别提交。核心仓库的 `origin` 是个人 fork，`upstream` 指向原项目。课程工作在 `course/qwen-inference`，保留 `master` 跟踪上游。请用各自的 Git 身份提交实际完成的工作。

资料仓库的 `main` 也保留在 [fork 的 course/materials 分支](https://github.com/L1rics06/llama.cpp/tree/course/materials)，保留同一批提交的全部历史。新电脑可用以下命令同步。本机已配置 `fork` 远端，可在资料仓库推送 `origin main` 后执行 `git push fork` 更新副本。

```powershell
git -C materials push https://github.com/L1rics06/llama.cpp.git main:refs/heads/course/materials
```

## 提交前核对

- **35% 优化效果**　同一测法报告基线、优化后数据、离散程度和代价。
- **30% 代码质量与可复现**　保留构建与运行命令、版本、脚本、测试及原始测量。
- **25% 报告**　按六节组织，保留 AI 使用说明，导出 PDF。
- **10% 提交规范**　核对上游、核心、资料三个公开链接，提供 commit、来源、许可和 PR 记录。
- **上游 PR**　[ggml-org/llama.cpp#36471](https://github.com/ggml-org/llama.cpp/pull/36471) 于 2027 年 1 月 1 日提交。[审查与检查记录](https://github.com/ggml-org/llama.cpp/pull/36471/checks)以 GitHub 为准。

公开版本不存放学号、个人对话、课程模板原件或模型权重。学习通填写内容与带个人信息的 PDF 在本机准备。
