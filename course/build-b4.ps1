[CmdletBinding()]
param([ValidateRange(1, 64)][int]$Jobs = 8, [string]$Generator = 'Visual Studio 18 2026')
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$build = Join-Path $root 'build-course-b4-cpu'
$original = Join-Path $root 'build-course-cpu/bin/Release'
if (!(Test-Path "$original/qwen-step.exe")) { throw 'Run build-cpu.ps1 first' }
cmake -S $root -B $build -G $Generator -A x64 -DGGML_CUDA=OFF -DGGML_NATIVE=ON `
    -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_BUILD_SERVER=OFF `
    -DLLAMA_BUILD_APP=OFF -DLLAMA_OPENSSL=OFF -DGGML_COURSE_B4=ON
if ($LASTEXITCODE -ne 0) { throw 'B4 configuration failed' }
cmake --build $build --config Release --parallel $Jobs --target ggml-cpu
if ($LASTEXITCODE -ne 0) { throw 'B4 build failed' }
# Use the A3 front ends and runtime unchanged. Replace only ggml-cpu.dll.
$bin = Join-Path $build 'bin/Release'
foreach ($file in 'llama-bench.exe','llama-bench-impl.dll','llama-common.dll','llama.dll',
                  'ggml.dll','ggml-base.dll','qwen-step.exe') {
    Copy-Item -LiteralPath (Join-Path $original $file) -Destination $bin -Force
}
