##### **SUMMARY**

**PCB Relay Capacity:** 84 Theoretical, \~70-75 Practical



**Total PCBs:**

**Total PCBs, each rounded to nearest 5:**

**Total Designs:**







##### **Data RAM:**

**Relays:** 576

**Reed Relays:** 48

**PCBS:** 12

**PCB Designs:** 1 (48 relays, 1 reed relay per PCB)

*Note: DIP switches used to select address range of each RAM sub-card.*



**PCB 1-12 Requires:**

* DAB\[0..5]
* DATARAM\_EN
* DATA\_WRITE



**PCB 1-12 Exports:**

* DDB\[0..7]



**DIP Switches:**

Card Slot	Words Handled	Target Bus (A5...A2)	DIP Switches to turn ON

Card 0		0 to 3		0 0 0 0			2, 4, 6, 8

Card 1		4 to 7		0 0 0 1			2, 4, 6, 7

Card 2		8 to 11		0 0 1 0			2, 4, 5, 8

Card 3		12 to 15	0 0 1 1			2, 4, 5, 7

Card 4		16 to 19	0 1 0 0			2, 3, 6, 8

Card 5		20 to 23	0 1 0 1			2, 3, 6, 7

Card 6		24 to 27	0 1 1 0			2, 3, 5, 8

Card 7		28 to 31	0 1 1 1			2, 3, 5, 7

Card 8		32 to 35	1 0 0 0			1, 4, 6, 8

Card 9		36 to 39	1 0 0 1			1, 4, 6, 7

Card 10		40 to 43	1 0 1 0			1, 4, 5, 8

Card 11		44 to 47	1 0 1 1			1, 4, 5, 7





##### **Code RAM \[TBC]:**

**Relays:** 960

**Reed Relays:** 64

**PCBS:** 16

**PCB Designs:** 1 (60 relays, 1 reed relay per PCB)

*Note: DIP switches used to select address range of each RAM sub-card.*



**PCB 1-12 Requires:**

* CAB\[0..5]
* CODERAM\_EN
* CODE\_WRITE



**PCB 1-12 Exports:**

* CDB\[0..10]



**DIP Switches:**

Card Slot	Words Handled	Target Bus (A5...A2)	DIP Switches to turn ON

Card 0		0 to 3		0 0 0 0			2, 4, 6, 8

Card 1		4 to 7		0 0 0 1			2, 4, 6, 7

Card 2		8 to 11		0 0 1 0			2, 4, 5, 8

Card 3		12 to 15	0 0 1 1			2, 4, 5, 7

Card 4		16 to 19	0 1 0 0			2, 3, 6, 8

Card 5		20 to 23	0 1 0 1			2, 3, 6, 7

Card 6		24 to 27	0 1 1 0			2, 3, 5, 8

Card 7		28 to 31	0 1 1 1			2, 3, 5, 7

Card 8		32 to 35	1 0 0 0			1, 4, 6, 8

Card 9		36 to 39	1 0 0 1			1, 4, 6, 7

Card 10		40 to 43	1 0 1 0			1, 4, 5, 8

Card 11		44 to 47	1 0 1 1			1, 4, 5, 7

Card 12		48 to 51	1 1 0 0			1, 3, 6, 8

Card 13		52 to 55	1 1 0 1			1, 3, 6, 7

Card 14		56 to 59	1 1 1 0			1, 3, 5, 8

Card 15		60 to 63	1 1 1 1			1, 3, 5, 7







##### **Program Counter:**

**Relays:** 61

**PCBS:** 1

**PCB Designs:** 1



**PCB 1 Requires:**

* PCBA\[0..5]
* BRANCH\_ENABLE
* PC\_RESET
* PROGRAM
* T1
* T2



**PCB 1 Exports:**

* CAB\[0..5]











##### **Arithmetic Logic Unit \[FIXED]:**

**Relays:** 197

**PCBS:** 3

1. ALU Adder: \[ADD, ADDI, SUB, CMP, CMPI] (81 relays) ❌ may need to move some functionality to card 3 -> use ALU\_RES\_A or B bus for intercommunication
2. ALU Bitwise: \[AND, ANDI], \[OR], \[XOR] (18 + 24 + 24 = 66 relays)
3. ALU Shifter + Zero Flag: \[SHL], \[SHR], \[NOT] (8 + 8 + 16 + 18 = 50 relays)

**PCB Designs:** 3



















##### **Arithmetic Logic Unit \[OLD]:**

**Relays:** 227

**PCBS:** 3

1. ALU Adder: \[ADD, ADDI, SUB, CMP, CMPI] (74 relays)
2. ALU Bitwise: \[AND, ANDI], \[OR], \[XOR], \[3 in result-OR] (11 + 17 + 17 + 24 = 69 relays)
3. ALU Shifter + Zero Flag: \[SHL], \[SHR], \[NOT], \[5 in result-OR] (8 + 8 + 10 + 40 + 18 = 84 relays)

**PCB Designs:** 3



**PCB 1 Requires:**

* BUSA\[0..7]
* BUSB\[0..7]
* CMPI
* CMP
* SUB
* ADD
* ADDI



**PCB 1 Exports:**

* ALU\_RESA\[0..7]





**PCB 2 Requires:**

* BUSA\[0..7]
* BUSB\[0..7]
* AND
* ANDI
* OR
* XOR



**PCB 2 Exports:**

* ALU\_RESB\[0..7]





**PCB 3 Requires:**

* BUSA\[0..7]
* BUSB\[0..7]
* ALU\_RESA\[0..7]
* ALU\_RESB\[0..7]
* SHL
* SHR
* NOT
* CMP
* CMPI
* ALU\_OUT\_EN
* T1
* RESET



**PCB 3 Exports:**

* ALU\_OUT\[0..7]
* ZF







##### **Control Unit:**

**Relays:** 375

**PCBS:** 7

1. Operation Decoders + Branch Control \[BR, JMP, JMP\_IND, JZ, JNZ]: (35 + 16 = 51 relays)
2. Bus Isolators: \[LDI, MOV], \[LDR, LDR\_IND, STR, STR\_IND], \[Receive from ALU] (10 + 42 + 8 = 60 relays)
3. Operand Bus Multiplexers (56 relays)
4. Register Card 1: R0 (52 relays)
5. Register Card 2: R1 (52 relays)
6. Register Card 3: R2 (52 relays)
7. Register Card 4: R3 (52 relays)

*Note: Despite inefficient filling of relays over the registers (only 58% relay capacity per PCB), with simple dip switches or solder pads, we can use a single PCB design across all four register cards, which would not be possible with optimal filling of relays as each PCB would have a different share of each registers relays. It would only reduce the PCB count by 1, while increasing the design count by 2.*

**PCB Designs:** 4



**PCB 1 Requires:**

* CDB\[0..10]
* T1 \[*Can be removed by adding a Write To Decoder on each register card, rather than one on the operation decoder card] **--> i think i'll do this***



**PCB 1 Exports:**

* LDI
* LDR
* STR
* ADDI
* ANDI
* CMPI
* BR
* EXT
* ADD
* SUB
* AND
* OR
* XOR
* SHL
* SHR
* NOT
* CMP
* MOV
* LDR\_IND
* STR\_IND
* JMP\_IND
* HALT
* REG\_WRITE
* ALU\_OUT\_EN





**PCB 2 Requires:**

* BUSA\[0..7]
* BUSB\[0..7]
* CDB\[6..7]
* ALU\_OUT\[0..7]
* DDB\[0..7]
* LDI
* MOV
* LDR
* LDR\_IND
* STR
* STR\_IND
* T0
* T1
* ALU\_OUT\_EN
* ZF
* BR
* JMP\_IND



**PCB 2 Exports:**

* BUSC\[0..7\*\*]\*\*
* DAB\[0..5]
* DDB\[0..7]
* PCBA\[0..5]
* DATA\_WRITE
* DATARAM\_EN
* BRANCH\_ENABLE





**PCB 3 Requires:**

* CDB\[0..10]
* R0\_\[0..7]
* R1\_\[0..7]
* R2\_\[0..7]
* R3\_\[0..7]
* EXT



**PCB 3 Exports:**

* BUSA\[0..7]
* BUSB\[0..7]





**PCB 4-7 Requires:**

* BUSC\[0..7]
* R0\_T1
* R1\_T1
* R2\_T1
* R3\_T1
* T2
* RESET



**PCB 4-7 Exports:**

* R0\_\[0..7]
* R1\_\[0..7]
* R2\_\[0..7]
* R3\_\[0..7]

