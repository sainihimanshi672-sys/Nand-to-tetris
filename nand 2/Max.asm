
// Computes maximum of RAM[0] and RAM[1]
// Stores the result in RAM[2]

    @R0
    D=M

    @R1
    D=D-M

    @OUTPUT
    D;JGT

// If R1 is greater than or equal to R0
    @R1
    D=M
    @R2
    M=D

    @END
    0;JMP

(OUTPUT)
// If R0 is greater than R1
    @R0
    D=M
    @R2
    M=D

(END)
    @END
    0;JMP
