Instruction Format (11bits):

\[Opcode: 3 bits]\[Register: 2 bits]\[Address/Immediate: 6 bits]

\[   10  9  8    |      7   6      |  5   4   3   2   1   0  ]



Registers:



Data buses and memory are 8-bit wide. Instruction memory is 11-bit wide.

Address buses are 6-bit wide.



4 general purpose 8-bit registers R0, R1, R2, and R3.

ALU contains a single, global Zero flag.



Instruction Set:

✅000 - LDI Rx, Imm6: Loads 6-bit immediate into Rx (zero-extended to 8-bit).

✅001 - LDR Rx, \[Addr6]: Load Rx from absolute data RAM address.

✅010 - STR Rx, \[Addr6]: Store Rx to absolute Data RAM address.

☑️011 - ADDI Rx, Imm6: Add immediate 6-bit value to Rx.

☑️100 - ANDI Rx, Imm6: Bitwise AND 6-bit immediate with Rx.

☑️101 - CMPI Rx, Imm6: Compare Rx with immediate (subtracts Imm6 from Rx, updates Zero flag, discards result).

✅110 - BR Cond, Addr6: Branch to code Address. The 2-bit register field dictates the condition:

&#x09;✅00 = JMP (Unconditional)

&#x09;✅01 = JZ (Jump if Zero flag set)

&#x09;✅10 = JNZ (Jump if Zero flag not set)

&#x09;✅11 = Not implemented

111 - EXT Rx, Ry, EXT\_Op: Extension Opcode. The 6-bit address field becomes \[Ry: 2 bits]\[EXT\_Op: 4 bits]

&#x09;☑️0000 = ADD (Rx = Rx + Ry)

&#x09;☑️0001 = SUB (Rx = Rx - Ry)

&#x09;☑️0010 = AND (Rx = Rx \& Ry)

&#x09;☑️0011 = OR (Rx = Rx | Ry)

&#x09;☑️0100 = XOR (Rx = Rx XOR Ry)

&#x09;☑️0101 = SHL (Shift Rx left by 1)

&#x09;☑️0110 = SHR (Shift Rx right by 1)

&#x09;☑️0111 = NOT (Invert all bits in Rx)

&#x09;☑️1000 = CMP (Compare Rx with Ry, updates Zero flag, discards result)

&#x09;✅1001 = MOV (Rx = Ry)

&#x09;✅1010 = LDR\_IND (Load Rx from the absolute Data RAM address pointed to by Ry)

&#x09;✅1011 = STR\_IND (Store Rx to the absolute Data RAM address pointed to by Ry)

&#x09;✅1100 = JMP\_IND (Jump to the code address stored in the lowest 6 bits of Ry)

&#x09;✅1101 = Available for future implementation

&#x09;✅1110 = Available for future implementation

&#x09;✅1111 = HALT (Resets the Run SR Latch, stops clock)





MMIO Layout: (Data RAM 0x30 to 0x3F)

The computer will be intended to be populated with Data RAM up to 48 bytes

(nothing stopping you from increasing it further to 64 bytes, you just decrease

the number of MMIO supported)

&#x09;0x30 - RNG\_DATA (Read-Only): Returns an 8-bit random number.

&#x09;0x31 - JOY\_INPUT (Read-Only): 0x00=None, 0x01=Right, 0x02=Left, 0x04=Down, 0x08=Up, 0x10=Fire, can be extended.

&#x09;☑️0x32 - VDU\_ON (Write-Only): Write a pixel coordinate (0 to 63) here, and the hardware turns that matrix pixel on

&#x09;☑️0x33 - VDU\_OFF (Write-Only): Write a pixel coordinate (0 to 63) here, and the hardware turns that matrix pixel off

&#x09;0x34-0x3F can be used for further peripherals / expansions.

