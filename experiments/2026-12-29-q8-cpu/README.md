# Qwen3-1.7B Q8_0 CPU 线程预实验

12 月 29 日，使用 [A1 的官方量化文件](https://github.com/L1rics06/llama.cpp/blob/course/qwen-inference/course/A1.md)。笔记本接电，Windows 高性能模式，CPU 后端，不绑核。先用工具默认设置，后指定 6 线程。两次都使用默认预热，每项测 5 次。表中为 llama-bench 报告的平均吞吐 ± 标准差，单位 tokens/s。

| 阶段 | 默认 14 线程 | 6 线程 | 6 线程相对默认变化 |
| --- | ---: | ---: | ---: |
| 提示处理 pp512 | 102.77 ± 7.08 | 81.65 ± 8.92 | -20.6% |
| 逐步生成 tg128 | 26.80 ± 1.62 | 25.98 ± 0.86 | -3.0% |

两项采用独立的合成负载。相对变化按同阶段平均吞吐量相除后减一计算。这轮只筛选候选配置，尚未交换顺序复测，不能据此认定最优线程数或瓶颈，也没有测量量化收益。没有设置核心亲和性，6 线程不能直接解释为只使用性能核。

本轮没有观察到 6 线程提速。生成阶段平均值的差距小于组内标准差，先保留默认设置。后续先做同源量化，比较各自基线，再决定是否扩大线程搜索。

## 复现

在核心仓库运行。脚本版本为 b4b9d66c2，可执行文件报告的构建版本为 40ac95b10，两者之间仅改动 course 目录。详见[机器环境](../environment.md)。两个标准错误日志均为空。以下 JSON 保存了命令、哈希与原始样本。

```powershell
python course/bench.py ../local/models/Qwen3-1.7B-Q8_0.gguf
python course/bench.py ../local/models/Qwen3-1.7B-Q8_0.gguf --threads 6
```

- 默认值的[运行清单](default/run.json)和[原始数据](default/bench.json)
- 6 线程的[运行清单](six/run.json)和[原始数据](six/bench.json)
