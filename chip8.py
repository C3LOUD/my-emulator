class Chip8:
    def __init__(self):
        # Memory: 4KB (4096 bytes)
        self.memory = [0] * 4096

        # 16 8-bit general purpose registers: V0 to VF
        self.V = [0] * 16

        # Index register (I) - 16-bit
        self.I = 0

        # Program Counter (PC) - start at 0x200
        # Memory from 0x00 to 0x1FF was reserved for interpreter code, sprites, system variables
        self.pc = 0x200

        # stack for subroutine calls (max 16 levels)
        self.stack = []

        # Delay and Sound timers (8-bit)
        self.delay_timer = 0
        self.sound_timer = 0

        # Display: 64 * 32 pixels, 1-bit monochrome (0 or 1)
        self.display = [0] * (64 * 32)

        # Keypad state: 16 keys (0x0 to 0xF)
        self.keys = [0] * 16

        # Draw flag - emulator can use this to know when to update screen
        self.draw_flag = False

    def load_rom(self, filename):
        with open(filename, "rb") as f:
            rom_bytes = f.read()

        for i in range(len(rom_bytes)):
            self.memory[0x200 + i] = rom_bytes[i]

    def cycle(self):
        high_byte = self.memory[self.pc]
        low_byte = self.memory[self.pc + 1]

        opcode = (high_byte << 8) | low_byte

        print(f"PC: {self.pc:03X}, Opcode: {opcode:04X}")
        self.pc += 2
        self.decode_opcode(opcode)

    def decode_opcode(self, opcode):
        nnn = opcode & 0x0FFF
        n = opcode & 0x000F
        x = (opcode & 0x0F00) >> 8
        y = (opcode & 0x00F0) >> 4
        kk = opcode & 0x00FF

        print(f"Decoded: NNN={nnn:03X}, N={n:X},X={x:X}, Y={y:X}, KK={kk:02X}")
