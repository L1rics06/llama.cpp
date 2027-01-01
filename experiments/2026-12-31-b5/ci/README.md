# B5 本机 CPU 持续集成记录

2026-12-31，候选 [df220ea96](https://github.com/L1rics06/llama.cpp/commit/df220ea966548a7b98996cc18a18d3ba45928c21) 的独立工作树。Windows x64、i7-13650HX、MSVC 19.50、Ninja Release、CPU AVX2 + AVX-VNNI。关闭 LLAMA_FATAL_WARNINGS。保留[阶段退出码摘录](stages.txt)，未上传含本机路径、网络信息的完整构建日志。

| 阶段 | 观察 |
|---|---|
| [主测试](main.txt) | 19/19 通过 |
| CPU test-backend-ops | 30,503/30,503 通过，1/1 后端。另对[单线程单列子集](single.txt)复测 14/14 |
| test_llama_archs_tensor_split | CPU 构建无适用任务，未运行多 GPU 测试 |
| embd_bge_small、rerank_tiny | 阶段退出码均为 0 |
| test_scripts | GGUF 分片和量化脚本退出码 0 |
| [Qwen3-0.6B-Base](qwen3-0.6b.csv) | 12 种格式，11 种 PPL 低于 20。Q2_K 为 67.3273，[脚本](https://github.com/L1rics06/llama.cpp/blob/df220ea966548a7b98996cc18a18d3ba45928c21/ci/run.sh#L375-L389)豁免此项。生成、重要性矩阵和上下文测试阶段完成 |
| [模型组复跑](model.txt) | 5/5 通过。原整趟最后一步退出 127，复跑该阶段退出 0 |

CI 是在指定提交上重建程序并重复执行一组检查。编译检查能否构建，算子测试检查数值，模型组再检查模型加载和上下文等行为。普通多线程测试可能绕过新函数，因此另做单列单线程、极值、[CPU 与 CUDA 子集](../README.md)和 [1.7B 的 WikiText 回归](../wiki/wiki.json)。独立测速使用另一组仅替换 CPU DLL 的程序。这里没有上游 GitHub Actions 结果。

## Windows 复现要点

按[上游 CI 说明](https://github.com/L1rics06/llama.cpp/blob/df220ea966548a7b98996cc18a18d3ba45928c21/ci/README.md)准备独立空工作树、独立输出目录和模型缓存。在 x64 开发者环境的 Git Bash 中准备 Python、CMake、Ninja、wget、bc、ccache、unzip、timeout 和 time。示例中的路径以工作树根目录为起点。脚本会重建 build-ci-release 和 models-mnt，不要指向现有数据。运行时使用外部 CMake 工具链，指定 CMAKE_SYSTEM_PROCESSOR 与 CMAKE_HOST_SYSTEM_PROCESSOR 为 AMD64，令 GGML_AVX_VNNI 为 ON，并检查配置日志识别到 x86。

```bash
export RUNNER_OS=Windows GG_BUILD_NINJA=1 GG_BUILD_HIGH_PERF=1 GG_BUILD_EXTRA_TESTS_0=1
export CL=-utf-8 LLAMA_FATAL_WARNINGS=OFF LLAMA_ARG_THREADS=14 CTEST_PARALLEL_LEVEL=3
export CMAKE_TOOLCHAIN_FILE="$(cygpath -w ../toolchain.cmake)"
bash ./ci/run.sh ../ci-out ../ci-cache
```

初次运行缺 wget，补齐后重新构建。最后一组将环境赋值放在 time 之前，Git Bash 在该位置寻找外部程序失败。单独运行 CTest 时 stories15M 一度下载超时，恢复代理并通过原 SHA-256 校验后 5/5 通过。再在相同源码和缓存下加载上游函数，用 Bash 计时函数包装命令，单独复跑 gg_run ctest_with_model_release 也通过。对应 CTest 命令如下。

```bash
export LLAMACPP_TEST_MODELFILE="$(realpath ../ci-cache/models/qwen3/0.6B/ggml-model-q4_0.gguf)"
ctest --test-dir build-ci-release -C Release --output-on-failure -L model
```

[辅助模型与输入来源](../../../sources/README.md) · [主实验及测量范围](../README.md)
