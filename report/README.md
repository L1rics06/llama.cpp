# Qwen3 量化与 SIMD 推理优化

[公开报告 PDF，6 页](Qwen3.pdf) · [上游 PR #36471](https://github.com/ggml-org/llama.cpp/pull/36471) · [Word 生成脚本](build.py) · [原始实验记录](../experiments/) · [数据来源](../sources/)

按课程 Word 模板生成。正文所列数值为上述归档的固定快照，图 1 从 A4 的 summary.csv 重绘。公开版隐去姓名和学号。上游 PR 状态以报告生成时为准。

## 本地重建

需要 Python、python-docx、matplotlib、微软雅黑字体和课程提供的 Word 模板。将原件放在工作区 local/course/项目报告模板.docx，从工作区根目录运行 `python materials/report/build.py`，用 Word 打开 local/submit/public.docx 导出 PDF。

个人提交版由 `python materials/report/build.py --private` 生成，另需在 local/submit/private.json 填写 name 和 id 两个字符串字段。输出 report.docx 和 xuexitong.txt 仅供本人提交，不纳入 Git。编辑后需重新导出 PDF。

## 复核路径

| 课程评分项 | 报告位置 | 复查材料 |
|---|---|---|
| 优化效果 35% | 第 4 页固定设备与固定格式的对照，第 5 页固定指令集的代码对照 | [设备实测](../experiments/2026-12-30-a4/summary.csv)、[代码对照](../experiments/2026-12-31-b5/summary.csv) |
| 代码质量与可复现 30% | 第 3 页实验设置，第 6 页数值检查 | [构建、运行与测试](https://github.com/L1rics06/llama.cpp/tree/course/qwen-inference/course)、[本机 CI](../experiments/2026-12-31-b5/ci/) |
| 项目报告 25% | 六个固定章节，含系统流程图、实测表格和 AI 使用说明 | [逐题记录](../experiments/2026-12-30-a5/quality/answers.csv)、[模型和输入来源](../sources/) |
| 提交规范 10% | 首页链接，结论页的提交记录 | [PR 提交记录](../docs/b5-pr.md)、[讨论过程](../discussions/)、[答辩稿](../slides/Qwen3.pptx) |

克隆两个仓库后，在工作区根目录运行 `python core/course/verify_results.py` 即可离线复算。上游合并属于单独加分项，合并状态以 PR 页面为准。
