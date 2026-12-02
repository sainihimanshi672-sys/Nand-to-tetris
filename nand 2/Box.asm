
// Nand2Tetris Capstone Project
// K = 51
// Starting row = 51
// Ending row = 70
// Width = 64 pixels
// Height = 20 rows
// Screen starting address = 18016

(LOOP)
    @KBD
    D=M
    @CLEAR_START
    D;JEQ

// DRAW BLACK BOX

    @18016
    D=A
    @rowAddr
    M=D

    @20
    D=A
    @rows
    M=D

(DRAW_ROW)
    @rows
    D=M
    @LOOP
    D;JEQ

    @4
    D=A
    @words
    M=D

(DRAW_WORD)
    @words
    D=M
    @NEXT_DRAW_ROW
    D;JEQ

    @rowAddr
    A=M
    M=-1

    @rowAddr
    M=M+1

    @words
    M=M-1

    @DRAW_WORD
    0;JMP

(NEXT_DRAW_ROW)
    @28
    D=A
    @rowAddr
    M=D+M

    @rows
    M=M-1

    @DRAW_ROW
    0;JMP

// CLEAR BOX

(CLEAR_START)
    @18016
    D=A
    @rowAddr
    M=D

    @20
    D=A
    @rows
    M=D

(CLEAR_ROW)
    @rows
    D=M
    @LOOP
    D;JEQ

    @4
    D=A
    @words
    M=D

(CLEAR_WORD)
    @words
    D=M
    @NEXT_CLEAR_ROW
    D;JEQ

    @rowAddr
    A=M
    M=0

    @rowAddr
    M=M+1

    @words
    M=M-1

    @CLEAR_WORD
    0;JMP

(NEXT_CLEAR_ROW)
    @28
    D=A
    @rowAddr
    M=D+M

    @rows
    M=M-1

    @CLEAR_ROW
    0;JMP
