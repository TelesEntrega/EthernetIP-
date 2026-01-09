@echo off
call "C:\Program Files\Microsoft Visual Studio\18\Community\Common7\Tools\VsDevCmd.bat" -arch=x64 -host_arch=x64
cd cpp_adapter/build
echo Compilando com log...
cmake --build . --config Release > ../build_log.txt 2>&1
echo Concluido.
