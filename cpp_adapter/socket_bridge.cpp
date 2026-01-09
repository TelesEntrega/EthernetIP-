#include "socket_bridge.h"
#include <iostream>
#include <cstring>

SocketBridge::SocketBridge(int port)
    : port_(port)
    , listen_socket_(INVALID_SOCKET)
    , client_socket_(INVALID_SOCKET)
    , winsock_initialized_(false)
{
}

SocketBridge::~SocketBridge() {
    cleanup();
}

bool SocketBridge::initialize() {
    // Initialize Winsock
    WSADATA wsaData;
    int result = WSAStartup(MAKEWORD(2, 2), &wsaData);
    if (result != 0) {
        std::cerr << "WSAStartup failed: " << result << std::endl;
        return false;
    }
    winsock_initialized_ = true;
    
    // Create listening socket
    listen_socket_ = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP);
    if (listen_socket_ == INVALID_SOCKET) {
        std::cerr << "Socket creation failed: " << WSAGetLastError() << std::endl;
        return false;
    }
    
    // Set socket to reuse address
    int reuse = 1;
    setsockopt(listen_socket_, SOL_SOCKET, SO_REUSEADDR, (char*)&reuse, sizeof(reuse));
    
    // Bind to localhost:port
    sockaddr_in addr;
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = inet_addr("127.0.0.1");
    addr.sin_port = htons(port_);
    
    if (bind(listen_socket_, (sockaddr*)&addr, sizeof(addr)) == SOCKET_ERROR) {
        std::cerr << "Bind failed: " << WSAGetLastError() << std::endl;
        closesocket(listen_socket_);
        listen_socket_ = INVALID_SOCKET;
        return false;
    }
    
    // Start listening
    if (listen(listen_socket_, 1) == SOCKET_ERROR) {
        std::cerr << "Listen failed: " << WSAGetLastError() << std::endl;
        closesocket(listen_socket_);
        listen_socket_ = INVALID_SOCKET;
        return false;
    }
    
    std::cout << "[Socket Bridge] Listening on 127.0.0.1:" << port_ << std::endl;
    return true;
}

bool SocketBridge::acceptClient(int timeout_ms) {
    if (listen_socket_ == INVALID_SOCKET) {
        return false;
    }
    
    // Set non-blocking mode for accept with timeout
    fd_set readfds;
    FD_ZERO(&readfds);
    FD_SET(listen_socket_, &readfds);
    
    timeval tv;
    tv.tv_sec = timeout_ms / 1000;
    tv.tv_usec = (timeout_ms % 1000) * 1000;
    
    int sel_result = select(0, &readfds, NULL, NULL, &tv);
    if (sel_result <= 0) {
        // Timeout or error
        return false;
    }
    
    // Accept connection
    client_socket_ = accept(listen_socket_, NULL, NULL);
    if (client_socket_ == INVALID_SOCKET) {
        return false;
    }
    
    // Set client socket to non-blocking for receives
    u_long mode = 1;
    ioctlsocket(client_socket_, FIONBIO, &mode);
    
    std::cout << "[Socket Bridge] Python client connected" << std::endl;
    return true;
}

bool SocketBridge::sendToPython(const PLC_TO_PC& data) {
    if (!isConnected()) {
        return false;
    }
    
    int sent = send(client_socket_, (const char*)&data, sizeof(data), 0);
    if (sent == SOCKET_ERROR) {
        int error = WSAGetLastError();
        if (error != WSAEWOULDBLOCK) {
            std::cerr << "[Socket Bridge] Send failed: " << error << std::endl;
            closeClient();
            return false;
        }
    }
    
    return sent == sizeof(data);
}

bool SocketBridge::receiveFromPython(PC_TO_PLC& data) {
    if (!isConnected()) {
        return false;
    }
    
    int received = recv(client_socket_, (char*)&data, sizeof(data), 0);
    
    if (received == SOCKET_ERROR) {
        int error = WSAGetLastError();
        if (error == WSAEWOULDBLOCK) {
            // No data available (non-blocking)
            return false;
        }
        
        std::cerr << "[Socket Bridge] Receive failed: " << error << std::endl;
        closeClient();
        return false;
    }
    
    if (received == 0) {
        // Client disconnected gracefully
        std::cout << "[Socket Bridge] Python client disconnected" << std::endl;
        closeClient();
        return false;
    }
    
    if (received != sizeof(data)) {
        std::cerr << "[Socket Bridge] Partial data received: " << received << " bytes" << std::endl;
        return false;
    }
    
    return true;
}

void SocketBridge::closeClient() {
    if (client_socket_ != INVALID_SOCKET) {
        closesocket(client_socket_);
        client_socket_ = INVALID_SOCKET;
        std::cout << "[Socket Bridge] Client disconnected" << std::endl;
    }
}

void SocketBridge::cleanup() {
    closeClient();
    
    if (listen_socket_ != INVALID_SOCKET) {
        closesocket(listen_socket_);
        listen_socket_ = INVALID_SOCKET;
    }
    
    if (winsock_initialized_) {
        WSACleanup();
        winsock_initialized_ = false;
    }
}
