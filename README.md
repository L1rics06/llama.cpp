# Qwen 小模型的本机推理实验

计算机组成与体系结构课程项目 · 选题讨论中

**同一台笔记本上，把模型权重从 8 位压到约 4 位，读提示词和逐字回答分别能快多少？** 暂选 Qwen3-1.7B，先比较 CPU，再加入 RTX 4060 Laptop。实验尚未开始，所有配置都是候选方案。

| 入口 | 内容 |
| --- | --- |
| [核心仓库课程分支](https://github.com/L1rics06/llama.cpp/tree/course/qwen-inference/course) | 构建、测试、实验脚本 |
| [上游 llama.cpp](https://github.com/ggml-org/llama.cpp) | 推理框架、量化工具和基准实现 |
| [第一次选题讨论](discussions/001-topic.md) | 备选题目、工作量、可以自己实现的部分 |
| [从 Agent 到 CPU](docs/inference.md) | 推理分阶段、量化和内存带宽 |
| [实验设计](experiments/README.md) · [环境](experiments/environment.md) | 基线、指标、复现条件 |
| [来源记录](sources/README.md) · [报告提纲](report/README.md) · [答辩](slides/README.md) | 来源、许可、报告与演示 |

## 在 Windows 打开项目

从空目录开始，已搭好工作区的电脑可以直接打开 `qwen.code-workspace`。

```powershell
git clone -b course/qwen-inference https://github.com/L1rics06/llama.cpp.git core
git -C core remote add upstream https://github.com/ggml-org/llama.cpp.git
git clone https://github.com/L1rics06/qwen-materials.git materials
New-Item -ItemType Directory -Force -Path local/models,local/runs,local/course
code materials/qwen.code-workspace
```

两个仓库分别提交。核心仓库的 `origin` 是个人 fork，`upstream` 指向原项目。课程工作在 `course/qwen-inference`，保留 `master` 跟踪上游。请用各自的 Git 身份提交实际完成的工作。

## 提交前核对

- **35% 优化效果**　同一测法报告基线、优化后数据、离散程度和代价。
- **30% 代码质量与可复现**　保留构建与运行命令、版本、脚本、测试及原始测量。
- **25% 报告**　按六节组织，保留 AI 使用说明，导出 PDF。
- **10% 提交规范**　核对上游、核心、资料三个公开链接，提供 commit、来源、许可和 PR 记录。
- **上游 PR**　从实测发现的通用问题单独建分支，先查重再按[贡献指南](https://github.com/ggml-org/llama.cpp/blob/master/CONTRIBUTING.md)提交。合并加分另计 10%。当前还没有 PR。

公开版本不存放学号、个人对话、课程模板原件或模型权重。学习通填写内容与带个人信息的 PDF 在本机准备。
