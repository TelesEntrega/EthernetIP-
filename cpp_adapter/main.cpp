#include <iostream>
#include <thread>
#include <vector>
#include <cstring>
#include <csignal>
#include <atomic>

// Define WIN32_LEAN_AND_MEAN to prevent conflicts
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <winsock2.h>
#include <ws2tcpip.h>

extern "C" {
#include "opener_api.h"
#include "cipconnectionmanager.h"
#include "ports/generic_networkhandler.h" // Explicitly include generic handler
#include "cipassembly.h"
#include "ciptcpipinterface.h"
#include "cipqos.h"
#include "nvdata.h"
}

#include "data_structures.h"
#include "socket_bridge.h"
#include "config_reader.h"

// Global Configuration
ConfigReader g_config;

// Global Data Buffers
PLC_TO_PC g_plc_to_pc; // Assembly 101 (O->T, Consumed by Adapter)
PC_TO_PLC g_pc_to_plc; // Assembly 100 (T->O, Produced by Adapter)
std::atomic<bool> g_running(true);
SocketBridge* g_bridge = nullptr;

// Assembly Instance IDs
#define ASSEMBLY_INSTANCE_INPUT  100 // T->O (Producing, Adapter->PLC)
#define ASSEMBLY_INSTANCE_OUTPUT 101 // O->T (Consuming, PLC->Adapter)
#define ASSEMBLY_INSTANCE_CONFIG 102

// Assembly Data Storage for OpENer
EipUint8 g_assembly_data_100[32]; // T->O (32 bytes data, OpENer adds 2-byte header)
EipUint8 g_assembly_data_101[32]; // O->T (32 bytes data, OpENer strips 2-byte header)

void signal_handler(int signal) {
    g_running = false;
}

// OpENer Callback: Data received from Scanner (PLC) -> Adapter (PC)
extern "C" EipStatus AfterAssemblyDataReceived(CipInstance *pa_pstInstance) {
    if (pa_pstInstance->instance_number == ASSEMBLY_INSTANCE_OUTPUT) {
        // OpENer has updated the assembly data (attribute 3) with data received from network
        // We copy it to our global struct for Python
        
        CipAttributeStruct* pAttr = GetCipAttribute(pa_pstInstance, 3);
        if (pAttr && pAttr->data) {
             std::memcpy(&g_plc_to_pc, pAttr->data, sizeof(PLC_TO_PC));
             
             // Send to Python immediately (event driven)
             if (g_bridge) {
                 g_bridge->sendToPython(g_plc_to_pc);
             }
        }
    }
    return kEipStatusOk;
}

// OpENer Callback: Data about to be sent from Adapter (PC) -> Scanner (PLC)
extern "C" EipBool8 BeforeAssemblyDataSend(CipInstance *pa_pstInstance) {
    if (pa_pstInstance->instance_number == ASSEMBLY_INSTANCE_INPUT) {
        // Copy our latest data from Python to the OpENer buffer
        
        CipAttributeStruct* pAttr = GetCipAttribute(pa_pstInstance, 3);
        if (pAttr && pAttr->data) {
            std::memcpy(pAttr->data, &g_pc_to_plc, sizeof(PC_TO_PLC));
        }
    }
    return true; // Data is new/valid
}

// Required Global Functions for OpENer
extern "C" EipStatus ResetDevice(void) {
    CloseAllConnections();
    CipQosUpdateUsedSetQosValues();
    return kEipStatusOk;
}

extern "C" EipStatus ResetDeviceToInitialConfiguration(void) {
    CipQosResetAttributesToDefaultValues();
    ResetDevice();
    return kEipStatusOk;
}

extern "C" void *CipCalloc(size_t pa_nNumberOfElements, size_t pa_nSizeOfElement) {
    return calloc(pa_nNumberOfElements, pa_nSizeOfElement);
}

extern "C" void CipFree(void *pa_poData) {
    free(pa_poData);
}

extern "C" void RunIdleChanged(EipUint32 pa_nRunIdleValue) {
    (void)pa_nRunIdleValue;
}

extern "C" void CheckIoConnectionEvent(unsigned int pa_unOutputAssembly,
                            unsigned int pa_unInputAssembly,
                            IoConnectionEvent pa_eIOConnectionEvent) {
    (void)pa_unOutputAssembly;
    (void)pa_unInputAssembly;
    (void)pa_eIOConnectionEvent;
}

extern "C" void HandleApplication(void) {
    // Check if application needs to trigger a connection
    // For now, we don't trigger connections (we are Adapter/Target)
}

extern "C" EipStatus ApplicationInitialization(void) {
    std::cout << "========================================" << std::endl;
    std::cout << "OpENer Application Initialization" << std::endl;
    std::cout << "========================================" << std::endl;
    
    // CRITICAL: Disable Run/Idle headers for "Pure data" format
    // ISPSoft's "Pure data" format does NOT include Run/Idle headers
    CipRunIdleHeaderSetO2T(false);  // Disable for O->T (Consuming)
    CipRunIdleHeaderSetT2O(false);  // Disable for T->O (Producing)
    std::cout << "[Config] Run/Idle headers DISABLED (Pure data format)" << std::endl;
    
    // 1. Create Assembly Objects
    std::cout << "[Assembly 100] Creating with size: " << sizeof(g_assembly_data_100) << " bytes (T->O, Adapter->PLC)" << std::endl;
    CipInstance* pInstance100 = CreateAssemblyObject(ASSEMBLY_INSTANCE_INPUT, g_assembly_data_100, sizeof(g_assembly_data_100));
    if (pInstance100 == nullptr) {
        std::cerr << "[ERROR] Failed to create Assembly 100!" << std::endl;
        return kEipStatusError;
    }
    std::cout << "[Assembly 100] Created successfully" << std::endl;
    
    std::cout << "[Assembly 101] Creating with size: " << sizeof(g_assembly_data_101) << " bytes (O->T, PLC->Adapter)" << std::endl;
    CipInstance* pInstance101 = CreateAssemblyObject(ASSEMBLY_INSTANCE_OUTPUT, g_assembly_data_101, sizeof(g_assembly_data_101));
    if (pInstance101 == nullptr) {
        std::cerr << "[ERROR] Failed to create Assembly 101!" << std::endl;
        return kEipStatusError;
    }
    std::cout << "[Assembly 101] Created successfully" << std::endl;
    
    std::cout << "[Assembly 102] Creating with size: 0 bytes (Config)" << std::endl;
    CipInstance* pInstance102 = CreateAssemblyObject(ASSEMBLY_INSTANCE_CONFIG, nullptr, 0);
    if (pInstance102 == nullptr) {
        std::cerr << "[ERROR] Failed to create Assembly 102!" << std::endl;
        return kEipStatusError;
    }
    std::cout << "[Assembly 102] Created successfully" << std::endl;

    // 2. Configure Connection Points (Exclusive Owner)
    std::cout << "[Connection] Configuring Exclusive Owner Connection Point:" << std::endl;
    std::cout << "  - Connection Number: 0" << std::endl;
    std::cout << "  - Output Assembly (O->T): " << ASSEMBLY_INSTANCE_OUTPUT << std::endl;
    std::cout << "  - Input Assembly (T->O): " << ASSEMBLY_INSTANCE_INPUT << std::endl;
    std::cout << "  - Config Assembly: " << ASSEMBLY_INSTANCE_CONFIG << std::endl;
    
    ConfigureExclusiveOwnerConnectionPoint(0, ASSEMBLY_INSTANCE_OUTPUT, ASSEMBLY_INSTANCE_INPUT, ASSEMBLY_INSTANCE_CONFIG);
    
    std::cout << "[Connection] Configured successfully" << std::endl;
    std::cout << "========================================" << std::endl;
    std::cout << "OpENer Ready - Waiting for PLC connection..." << std::endl;
    std::cout << "========================================" << std::endl;

    return kEipStatusOk;
}

int main(int argc, char *argv[]) {
    signal(SIGINT, signal_handler);
    signal(SIGTERM, signal_handler);

    std::cout << "Starting OpENer Adapter (Win32)..." << std::endl;
    std::cout << "************************************************" << std::endl;
    std::cout << "***     NOVA VERSAO COM DEBUG ATIVADO        ***" << std::endl;
    std::cout << "************************************************" << std::endl;
    std::cout << "Compilado em: " << __DATE__ << " " << __TIME__ << std::endl;

    // Initialize Python Bridge
    // Note: Python Bridge logs to cout, so we see it.
    SocketBridge bridge(9000); 
    g_bridge = &bridge;
    
    if (!bridge.initialize()) { // CamelCase matched to header
        std::cerr << "Failed to initialize SocketBridge!" << std::endl;
        return 1;
    }
    
    std::cout << "SocketBridge initialized. Waiting for Python connection on port 9000..." << std::endl;
    // We don't block waiting for Python here, to allow OpENer to start.
    // Python will connect when it's ready.
    
    // Initialize OpENer
    EipUint16 unique_connection_id = 12345;
    if (CipStackInit(unique_connection_id) != kEipStatusOk) {
        std::cerr << "Failed to initialize CIP Stack" << std::endl;
        return 1;
    }
    
    // Load configuration from .env file
    std::cout << "[Config] Loading configuration from .env..." << std::endl;
    if (!g_config.loadFromFile(".env")) {
        std::cout << "[Config] Warning: Could not load .env, using defaults" << std::endl;
    }
    
    // Get Adapter IP from configuration (default: 192.168.0.247)
    std::string adapter_ip_str = g_config.get("ADAPTER_IP", "192.168.0.247");
    std::cout << "[Config] ADAPTER_IP = " << adapter_ip_str << std::endl;
    
    // Convert IP string to network byte order
    unsigned long adapter_ip = inet_addr(adapter_ip_str.c_str());
    if (adapter_ip == INADDR_NONE) {
        std::cerr << "[ERROR] Invalid ADAPTER_IP: " << adapter_ip_str << std::endl;
        std::cerr << "[ERROR] Using default: 192.168.0.247" << std::endl;
        adapter_ip = inet_addr("192.168.0.247");
    }
    
    // Set OpENer IP address BEFORE NetworkHandlerInitialize
    g_tcpip.interface_configuration.ip_address = adapter_ip;
    std::cout << "[MAIN] OpENer IP configured: " << adapter_ip_str << std::endl;

    if (NetworkHandlerInitialize() != kEipStatusOk) {
        std::cerr << "Failed to initialize Network Handler" << std::endl;
         ShutdownCipStack();
        return 1;
    }
    
    
    std::cout << "[MAIN] Calling ApplicationInitialization()..." << std::endl;
    EipStatus app_status = ApplicationInitialization();
    if (app_status != kEipStatusOk) {
        std::cerr << "[ERROR] ApplicationInitialization failed! Status: " << app_status << std::endl;
        ShutdownCipStack();
        return 1;
    }
    std::cout << "[MAIN] ApplicationInitialization() completed successfully" << std::endl;
    
    std::cout << "OpENer Stack initialized. Listening on 192.168.0.247" << std::endl;
    std::cout << "Cycle: 50ms" << std::endl;

    while (g_running) {
        // 1. Handle OpENer Network Events
        // This function handles the select(), receives packets, and triggers callbacks.
        if (NetworkHandlerProcessCyclic() != kEipStatusOk) {
             std::cerr << "NetworkHandlerProcessCyclic returned error, exiting..." << std::endl;
             g_running = false;
        }
        
        // Handle Python Bridge (simulated non-blocking)
        // Check if client connected (we need non-blocking/low timeout)
        
        static bool client_connected = false;
        if (!client_connected) {
             // Try to accept with 100ms timeout
             // This gives Python enough time to connect reliably
             if (bridge.acceptClient(100)) { 
                 client_connected = true;
                 std::cout << "Python Client Connected!" << std::endl;
             }
        }
        
        if (client_connected) {
            // Receive data from Python (PC_TO_PLC updates)
            // receiveFromPython is implemented as non-blocking in SocketBridge
            if (bridge.receiveFromPython(g_pc_to_plc)) {
                // g_pc_to_plc is updated.
                // It will be sent to PLC in BeforeAssemblyDataSend callback.
                // Debug output can be added here if needed
                // std::cout << "Recv Py: " << (int)g_pc_to_plc.command_flags << std::endl;
            }
        }
        
        // 3. Sleep?
        // NetworkHandlerProcessCyclic usually blocks in select() until event or timeout?
        // OpENer's select timeout is usually managed by the stack.
        // If we don't block here, we just spin.
        // However, generic_networkhandler.c implementations usually strictly follow time.
        // If NetworkHandlerProcessCyclic returns immediately, we should sleep.
        // But usually it waits.
        // Let's assume it handles timing or we add a small sleep to be safe.
        // std::this_thread::sleep_for(std::chrono::milliseconds(1));
    }

    std::cout << "Shutting down..." << std::endl;
    ShutdownCipStack();
    NetworkHandlerFinish();
    
    return 0;
}
