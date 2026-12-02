# Nand2Tetris Capstone — K = 51

## Project values
- K = 51
- Start row = 51
- Height = 20 rows (rows 51–70)
- Width = 16 × ((51 mod 4) + 1) = 64 pixels
- 64 pixels = 4 screen words per row
- First screen word address = 16384 + (32 × 51) = 18016
- K mod 3 = 0, so the duplicate-label warning condition is OFF.

## Files
- `Box.asm`: Hack assembly program. A pressed key draws a black 64 × 20 box; releasing all keys clears it.
- `assembler.py`: two-pass Python assembler that produces `Box.hack`.

## Step 1 — Assemble using Python
1. Install Python 3 if it is not already installed.
2. Put `Box.asm` and `assembler.py` in the same folder.
3. Open that folder in VS Code.
4. Open Terminal → New Terminal.
5. Run:

   `python assembler.py Box.asm 51`

6. Successful output should say `Assembly successful: Box.hack`.

## Step 2 — Run in the official CPU Emulator
1. Download and extract the official nand2tetris Software Suite.
2. Open the `tools` folder and launch `CPUEmulator`.
3. In CPU Emulator, choose File → Load Program.
4. Select the generated `Box.hack`.
5. Press the Run button.
6. Press a key in the emulator's Keyboard panel: the box should appear.
7. Release the key: the box should clear.

Use the emulator's keyboard panel for the key press/release. The program polls KBD continuously.

## Part A — HDL chips
Part A is verified separately in the Hardware Simulator. The report template shows CPU.tst, Memory.tst, and ComputerRect.tst results. The uploaded report does not contain complete CPU.hdl source code, so do not paste an invented CPU implementation. Use the CPU.hdl you built/verified in the lab, plus the standard Memory/Computer wiring required by your course. Run the matching `.tst` files in Hardware Simulator and capture your own successful screenshots.

## Important
The report uploaded as a reference uses K=41. This bundle updates Part B and Part C to K=51. Re-run the official tests and take fresh screenshots; do not reuse the K=41 screenshots as proof of K=51.
