# 开发机环境

建仓时从 Windows、驱动与构建工具读取。正式实验时重新记录版本。

| 项目 | 检查结果 |
| --- | --- |
| 系统 | Windows 11 家庭版中文版，10.0.26300 |
| CPU | Intel Core i7-13650HX，14 核 20 逻辑处理器 |
| 内存 | 约 32 GB |
| 独显 | NVIDIA GeForce RTX 4060 Laptop GPU，驱动报告 8188 MiB |
| NVIDIA 驱动 | 621.40 |
| 编译工具 | Visual Studio 2026，MSVC 工具集 14.50.35717，CMake 4.2.3 |
| 脚本 | Python 3.12.8，Git 2.54.0.windows.1 |
| 初始 CPU 配置 | Release x64，GGML_NATIVE=ON，GGML_CUDA=OFF，CMake 检测到 AVX2、FMA、F16C |

驱动可识别独显，当前命令行未找到 nvcc。CUDA 构建与 GPU 推理仍待验证。

## 初始检查

CPU Release 已构建，两个可执行程序的帮助命令均可启动。已检查量化工具列出 Q8_0 和 Q4_K_M，基准工具支持 JSON 输出。基准脚本的四项数据检查测试与命令预览通过。没有使用模型权重，本次检查不产生性能结论。
