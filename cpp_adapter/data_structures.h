#ifndef DATA_STRUCTURES_H
#define DATA_STRUCTURES_H

#include <stdint.h>

// Pack structs to 1-byte alignment (no padding)
// Critical for EtherNet/IP communication with AX-3 PLC
#pragma pack(push, 1)

/**
 * PLC → PC Data Structure (Assembly 101)
 * Total: 32 bytes (Pure data, OpENer strips 2-byte Class 1 sequence header)
 * Endianness: Little-endian (Windows default, matches AX-3 config)
 */
typedef struct {
    // 4 WORDs (unsigned 16-bit) - 8 bytes
    uint16_t w0;
    uint16_t w1;
    uint16_t w2;
    uint16_t w3;
    
    // 4 INTs (signed 16-bit) - 8 bytes
    int16_t i4;
    int16_t i5;
    int16_t i6;
    int16_t i7;
    
    // 4 REALs (32-bit float) - 16 bytes
    float r8;
    float r9;
    float r10;
    float r11;
} PLC_TO_PC;

/**
 * PC → PLC Data Structure (Assembly 100)
 * Total: 32 bytes (Pure data, OpENer adds 2-byte Class 1 sequence header)
 * Endianness: Little-endian
 */
typedef struct {
    // 16 INTs (signed 16-bit) - 32 bytes
    int16_t i0;
    int16_t i1;
    int16_t i2;
    int16_t i3;
    int16_t i4;
    int16_t i5;
    int16_t i6;
    int16_t i7;
    int16_t i8;
    int16_t i9;
    int16_t i10;
    int16_t i11;
    int16_t i12;
    int16_t i13;
    int16_t i14;
    int16_t i15;
} PC_TO_PLC;

#pragma pack(pop)

// Compile-time size validation
static_assert(sizeof(PLC_TO_PC) == 32, "PLC_TO_PC must be exactly 32 bytes");
static_assert(sizeof(PC_TO_PLC) == 32, "PC_TO_PLC must be exactly 32 bytes");

#endif // DATA_STRUCTURES_H
