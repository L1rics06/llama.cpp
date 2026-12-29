# 本地小模型推理实验

这是课程分支的 Windows CPU 工具。实验设计、输入来源和记录见[资料仓库](https://github.com/L1rics06/qwen-materials)。保留上游根目录的说明，课程改动集中在此目录。

在核心仓库根目录运行。需要 Python 3.11+、Git、CMake 和 Visual Studio 的 C++ 桌面开发工具（含 Windows SDK）。本机使用 VS 2026 和 CMake 4.2。VS 2022 可传入 `-Generator "Visual Studio 17 2022"`，切换生成器需使用新的构建目录。

```powershell
./course/build-cpu.ps1
python -m unittest discover -s course -v
python course/bench.py ../local/models/example.gguf --dry-run
```

构建生成 Release 版 `llama-bench` 和 `llama-quantize`，启用本机 CPU 指令集。仅处理本地模型，不依赖网络下载权重。设备列表可能为空，CPU 版本无可列出的加速卡。

选定输入后，将示例文件名换成实际的单文件 GGUF。先记录来源、修订号和量化过程，再运行下列命令。

```powershell
python course/bench.py ../local/models/example.gguf --threads 6 --repeats 5
```

保持上游默认预热，分别测 512 token 提示处理与 128 token 逐步生成。六线程仅为起点。每次运行在 `../local/runs/<UTC时间>/` 留下原始 JSON、标准错误和运行清单。清单记录当前 Git 版本，实际编译版本以原始 JSON 的 `build_commit` 为准。更改代码后先重新构建。记录失败原因，检查本地路径及敏感信息后再归档到资料仓库。

脚本检查两个阶段和每轮吞吐是否齐全。单元测试使用合成记录，不代表硬件跑分。真实请求的首字延迟和输出质量需要另测。
