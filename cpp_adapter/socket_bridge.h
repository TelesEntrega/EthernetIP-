#ifndef SOCKET_BRIDGE_H
#define SOCKET_BRIDGE_H

#include <winsock2.h>
#include <ws2tcpip.h>
#include "data_structures.h"

#pragma comment(lib, "Ws2_32.lib")

/**
 * TCP Socket Bridge for C++ ↔ Python Communication
 * Local socket on 127.0.0.1:9000
 */
class SocketBridge {
public:
    SocketBridge(int port = 9000);
    ~SocketBridge();
    
    // Initialize Winsock and create listening socket
    bool initialize();
    
    // Accept Python client connection (blocking or with timeout)
    bool acceptClient(int timeout_ms = 1000);
    
    // Send PLC→PC data to Python
    bool sendToPython(const PLC_TO_PC& data);
    
    // Receive PC→PLC data from Python (non-blocking)
    bool receiveFromPython(PC_TO_PLC& data);
    
    // Check if Python client is connected
    bool isConnected() const { return client_socket_ != INVALID_SOCKET; }
    
    // Cleanup
    void cleanup();
    
private:
    int port_;
    SOCKET listen_socket_;
    SOCKET client_socket_;
    bool winsock_initialized_;
    
    void closeClient();
};

#endif // SOCKET_BRIDGE_H
