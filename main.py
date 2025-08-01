from chip8 import Chip8

vm = Chip8()
vm.load_rom("roms/pong.ch8")

for _ in range(10):
    vm.cycle()
