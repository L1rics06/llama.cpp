# Qwen3 量化与 SIMD 推理优化

[公开报告 PDF，6 页](Qwen3.pdf) · [上游 PR #36471](https://github.com/ggml-org/llama.cpp/pull/36471) · [Word 生成脚本](build.py) · [原始实验记录](../experiments/) · [数据来源](../sources/)

按课程 Word 模板生成。正文所列数值为上述归档的固定快照，图 1 从 A4 的 summary.csv 重绘。公开版隐去姓名和学号。上游 PR 状态以报告生成时为准。

## 本地重建

需要 Python、python-docx、matplotlib、微软雅黑字体和课程提供的 Word 模板。将原件放在工作区 local/course/项目报告模板.docx，从工作区根目录运行 `python materials/report/build.py`，用 Word 打开 local/submit/public.docx 导出 PDF。

个人提交版由 `python materials/report/build.py --private` 生成，另需在 local/submit/private.json 填写 name、id 和 number 三个字符串字段。输出 report.docx 和 xuexitong.txt 仅供本人提交，不纳入 Git。编辑后需重新导出 PDF。

## 章节与核查要点

按课程模板整理，以下是写作清单。Word 或 LaTeX 原件在本机 `local/course/`。学习通信息模板将报告标注为必交，LaTeX 注释写选交，按评分截图与学习通模板准备 PDF。

1. **背景与选题**　描述本地一次工具调用，提出待检验的问题，区分基础与进阶目标。
2. **方法与系统结构**　画出提示词、分词、预填充、逐步生成和结果校验的数据流，标明测量边界与自行实现的部分。
3. **实验设置**　列出软硬件与编译参数、模型和输入来源、对照组、预热及重复次数。
4. **结果与分析**　先给原始数据汇总表，再画分阶段吞吐与质量图。用缓存、内存带宽和计算成本解释，保留不支持预期的结果。
5. **结论**　写清适用硬件、收益和代价，区分测得的现象与仍待验证的推测。
6. **AI 使用说明**　建仓阶段使用 Codex 辅助整理资料、提出实验方案、编写构建和基准脚本及测试。记录实际核验过程，后续按事实补充。

提交时填写题号、队员、上游与两个仓库链接以及 PR 状态。删除模板提示文字，在本机填写个人信息并检查导出 PDF。
