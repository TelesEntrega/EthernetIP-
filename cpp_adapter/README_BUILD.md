# Building the EtherNet/IP C++ Adapter

This guide explains how to compile the C++ EtherNet/IP Adapter on Windows.

## Prerequisites

1. **Visual Studio 2019 or newer** with C++ development tools
   - Download: https://visualstudio.microsoft.com/downloads/
   - During installation, select "Desktop development with C++"

2. **CMake 3.15 or newer**
   - Download: https://cmake.org/download/
   - OR install via Visual Studio (included in C++ tools)

3. **Windows SDK** (usually included with Visual Studio)

---

## Build Instructions

### Method 1: Using CMake GUI (Recommended for beginners)

1. Open CMake GUI
2. Set "Where is the source code" to: `cpp_adapter` folder
3. Set "Where to build the binaries" to: `cpp_adapter/build`
4. Click "Configure"
5. Select your Visual Studio version (e.g., "Visual Studio 16 2019")
6. Select platform: `x64`
7. Click "Generate"
8. Click "Open Project" to open in Visual Studio
9. In Visual Studio, select "Release" configuration
10. Build Solution (F7 or Build → Build Solution)

### Method 2: Using Command Line

Open "Developer Command Prompt for VS 2019" (or your VS version):

```cmd
cd cpp_adapter
mkdir build
cd build
cmake .. -G "Visual Studio 16 2019" -A x64
cmake --build . --config Release
```

---

## Output

The compiled executable will be in:
```
cpp_adapter\build\bin\Release\opener_adapter.exe
```

---

## Running the Adapter

```cmd
cd cpp_adapter\build\bin\Release
opener_adapter.exe
```

You should see:
```
========================================
  EtherNet/IP Adapter (Standalone)
========================================
[Socket Bridge] Listening on 127.0.0.1:9000
Waiting for Python client connection...
```

---

## Troubleshooting

### "Cannot open windows.h"
- Ensure Windows SDK is installed with Visual Studio
- Reinstall VS with "Desktop development with C++" workload

### "ws2_32.lib not found"
- Windows Sockets library should be included with Windows SDK
- Check Visual Studio installation

### "CMake not found"
- Add CMake to PATH, or use VS Developer Command Prompt

### Port 9000 already in use
- Check if another instance is running
- Change port in `main.cpp` and `socket_bridge.h` if needed

---

## Next Steps

1. **Test with Python**: Run the Python `eip_client.py` to connect
2. **Verify Data Exchange**: Check that data is sent/received correctly
3. **OpENer Integration** (Advanced): For real AX-3 PLC communication, integrate OpENer stack

---

## OpENer Integration (Future)

For production use with the AX-3 PLC:

1. Clone OpENer: https://github.com/EIPStackGroup/OpENer
2. Build OpENer for Windows
3. Link OpENer libraries in CMakeLists.txt
4. Implement Assembly 100/101/102 mapping
5. Replace simulated data with real EtherNet/IP I/O

See OpENer documentation for detailed integration steps.
