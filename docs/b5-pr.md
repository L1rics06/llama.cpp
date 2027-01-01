# B5 · 第一次向 llama.cpp 提交 PR

2027 年 1 月 1 日通过 GitHub CLI 提交了[正式 PR #36471](https://github.com/ggml-org/llama.cpp/pull/36471)，创建时为 Open，非草稿。包含 [2 个提交](https://github.com/ggml-org/llama.cpp/pull/36471/commits)，[4 个文件](https://github.com/ggml-org/llama.cpp/pull/36471/files)共增加 63 行，分支末端为 df220ea96。已披露 Codex 参与实现、测试、计时、分析和 PR 描述。审查意见和合并情况以 PR 时间线为准。

## 仓库和分支怎么选

| 用途 | 仓库 | 分支 |
|---|---|---|
| 希望合入的目标 base | ggml-org/llama.cpp | master |
| 请求审查的改动 head | L1rics06/llama.cpp | perf/q8-single-thread |
| 保留完整实验过程 | L1rics06/llama.cpp | course/qwen-inference |
| 保存原始数据和报告 | L1rics06/qwen-materials | main |

Fork 是自己名下的项目副本。Commit 记录本地的一组改动，push 将分支更新到自己的 GitHub 仓库。PR 请求维护者将指定分支的差异合入目标分支。只有维护者完成合并后，才能说该改动已进入上游。

## 先判断能不能提交

1. 阅读 [贡献指南](https://github.com/ggml-org/llama.cpp/blob/master/CONTRIBUTING.md)、[AI 规则](https://github.com/ggml-org/llama.cpp/blob/master/AGENTS.md) 和 [PR 模板](https://github.com/ggml-org/llama.cpp/blob/master/.github/pull_request_template.md)。提交者需要理解并负责每一行代码。首次贡献者保持一个开放 PR。
2. 提交前再检索 [Q8_0 x86 的开放 PR](https://github.com/ggml-org/llama.cpp/pulls?q=is%3Apr+is%3Aopen+Q8_0+x86) 和 [本人已有 PR](https://github.com/ggml-org/llama.cpp/pulls?q=is%3Apr+is%3Aopen+author%3AL1rics06)。比较 [#30036](https://github.com/ggml-org/llama.cpp/pull/30036) 的 VNNI 重排、[#32613](https://github.com/ggml-org/llama.cpp/pull/32613) 的块交错和 [#29359](https://github.com/ggml-org/llama.cpp/pull/29359) 的 −128 处理。如果已有工作覆盖同一个问题，避免重复开 PR。这里建议先在相关讨论或 issue 说明保留原始布局、单线程单列的适用范围，确认维护者是否希望保留独立路径。
3. 在本地 b5 工作树检查选中的提交与文件。保留候选分支与课程分支的隔离。上游有新提交并不自动意味着发生冲突，先检查受影响文件和合并结果。

```powershell
git fetch upstream master
git status --short --branch
git log --oneline upstream/master..HEAD
git diff --stat upstream/master...HEAD
git diff --check upstream/master...HEAD
git diff upstream/master...HEAD
```

4. 读懂代码的三个问题。为什么能把符号转到权重上？为什么 −128 不能直接取反？四行组失败后，哪一行开始由原函数接手？能结合汇编和反例解释，再准备公开提交。
5. 用[复现说明](https://github.com/L1rics06/llama.cpp/blob/course/qwen-inference/course/B5.md)和[验证记录](../experiments/2026-12-31-b5/README.md)核查数字、范围和限制。2027-01-01 对 master 9965d267d 模拟合并无冲突。实测基线仍是 4a1463166，候选 df220ea96。

## 已核查的实测记录

- i7-13650HX，MSVC Release，双方 AVX-VNNI，Qwen3-1.7B Q8_0，逻辑处理器 6。单线程 tg64 每版 6 个样本，10.32 ± 0.10 到 11.30 ± 0.26 token/s，+9.47%。14 线程 tg32 两轮 +4.10% 和 −0.92%，多线程不走补丁。[原始计时](../experiments/2026-12-31-b5/v2/)及[反序对照](../experiments/2026-12-31-b5/v2-control/)。
- [WikiText-2 raw v1](../experiments/2026-12-31-b5/wiki/) 两块共 1,022 个预测位置，单线程、微批次 1，两版均为 12.1440 ± 1.30709。仅压缩预测文件按字节校验。
- [本机 CPU CI](../experiments/2026-12-31-b5/ci/) 19 项主测试、30,503 项 CPU 算子、5 项模型测试通过。明确说明警告设置和最后一步单独复跑。[上游托管检查](https://github.com/ggml-org/llama.cpp/pull/36471/checks)另行记录。引用 [CUDA 14 项子集](../experiments/2026-12-31-b5/cuda.txt)时保留测试过滤条件。
- 若使用 Codex 辅助的公开文字，按上游要求在末尾附上 `_Written with Codex_`。本人核对代码与报告后再确认模板中的贡献条款。

## 在 GitHub 准备页面

打开[跨仓库比较](https://github.com/ggml-org/llama.cpp/compare/master...L1rics06:llama.cpp:perf/q8-single-thread)。检查顶部 base 和 head 与上表相同。当前应有两个提交和四个文件，第二个提交将单线程入口移到分块前。若出现 course、课程图表、模型权重或 Android 构建文件，应先纠正分支选择。

| 模板字段 | 需要自己核对的内容 |
|---|---|
| 标题 | 以 ggml-cpu 模块开头，标明 Q8_0、单线程和 AVX-VNNI，避免暗示所有 CPU 都加速 |
| Overview | 用两句英文说明改动和原因。写清对四行连续权重共享输入绝对值，保留已有布局 |
| Additional information | 给出相关讨论、测试 CPU、系统、编译配置、模型、适用范围。在折叠区放复现命令与完整实测输出，保留不利结果和未完成项 |
| Requirements | 保留模板原文。本人阅读且同意后才能作出确认。AI 披露填 YES，说明 Codex 参与代码编写、测试、结果整理和提交准备。按上游规则注明 AI 辅助 |

页面上的 Create pull request 和 Create draft pull request 都会公开内容。草稿也占用一个开放 PR 名额。提交后保存真实的上游 PR 链接、检查结果与 review 记录。课程记录中将候选提交、发起 PR 和被合并分别标记。

## 收到 review 后

在同一分支修改并补测，然后追加提交、推送该分支。现有 PR 自动更新。不要为同一修改另开 PR。出现红色 CI 时先查看第一个失败步骤，区分编译、正确性与环境错误。只陈述已经验证的事实，避免在无人请求时发布自动评论。收到合并通知后再记录最终上游提交。
