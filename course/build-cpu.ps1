[CmdletBinding()]
param(
    [ValidateRange(1, 64)][int]$Jobs = 8,
    [string]$Generator = 'Visual Studio 18 2026'
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$build = Join-Path $root 'build-course-cpu'

cmake -S $root -B $build -G $Generator -A x64 -DGGML_CUDA=OFF -DGGML_NATIVE=ON `
    -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_BUILD_SERVER=OFF `
    -DLLAMA_BUILD_APP=OFF -DLLAMA_OPENSSL=OFF
if ($LASTEXITCODE -ne 0) { throw 'CMake configuration failed' }

cmake --build $build --config Release --parallel $Jobs --target llama-bench llama-quantize llama-completion llama-tokenize
if ($LASTEXITCODE -ne 0) { throw 'Build failed' }

cmake -S $PSScriptRoot -B "$build/course" -G $Generator -A x64
if ($LASTEXITCODE -ne 0) { throw 'Course configuration failed' }
cmake --build "$build/course" --config Release --parallel $Jobs
if ($LASTEXITCODE -ne 0) { throw 'Course build failed' }

$bench = Join-Path $build 'bin/Release/llama-bench.exe'
& $bench --list-devices
if ($LASTEXITCODE -ne 0) { throw 'llama-bench failed to start' }
Write-Host "CPU tools ready in $(Split-Path -Parent $bench)"
