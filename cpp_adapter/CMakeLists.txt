cmake_minimum_required(VERSION 3.10)
project(opener_adapter CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include(GNUInstallDirs)

# ==============================================================================
# OpENer Integration
# ==============================================================================

# Configure OpENer options BEFORE adding subdirectory
set(OPENER_INSTALL_AS_LIB ON CACHE BOOL "Build OpENer as library" FORCE)
set(OpENer_TESTS OFF CACHE BOOL "Disable tests" FORCE)
set(BUILD_SHARED_LIBS OFF CACHE BOOL "Build static libs" FORCE)
set(OpENer_PLATFORM "WIN32" CACHE STRING "Platform" FORCE)

# OpENer Definitions
add_definitions(-DPC_OPENER_ETHERNET_BUFFER_SIZE=512)
add_definitions(-DOPENER_CONSUMED_DATA_HAS_RUN_IDLE_HEADER)
add_definitions(-DOPENER_PRODUCED_DATA_HAS_RUN_IDLE_HEADER=0)
add_definitions(-DRESTRICT=__restrict)
add_definitions(-D_CRT_SECURE_NO_WARNINGS)

# Add OpENer source
add_subdirectory(OpENer/source)

# Include OpENer headers
include_directories(
    OpENer/source/src
    OpENer/source/src/ports
    OpENer/source/src/ports/WIN32
    OpENer/source/src/ports/WIN32/sample_application
    OpENer/source/src/ports/nvdata
    OpENer/source/src/cip
    OpENer/source/src/enet_encap
    OpENer/source/src/utils
)

# ==============================================================================
# Adapter Application
# ==============================================================================

add_executable(opener_adapter 
    main.cpp 
    socket_bridge.cpp 
)

# Link against OpENer libraries and Windows sockets
# WIN32PLATFORM is the target name for Windows specific code in OpENer
target_link_libraries(opener_adapter 
    PRIVATE
    CIP
    ENET_ENCAP
    PLATFORM_GENERIC
    Utils
    NVDATA
    WIN32PLATFORM
    ws2_32
    iphlpapi
)

# Copy executable to bin directory for consistency
set_target_properties(opener_adapter PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin"
)
