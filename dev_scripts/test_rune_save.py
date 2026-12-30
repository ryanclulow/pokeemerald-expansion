"""Exercise the linked Emerald ROM with disposable flash. Requires unicorn and ARM binutils."""
from pathlib import Path
from struct import pack, unpack_from, pack_into
from subprocess import check_output

from unicorn import Uc, UC_ARCH_ARM, UC_MODE_THUMB, UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_PC, UC_ARM_REG_LR, UC_ARM_REG_SP

symbols = {}
for line in check_output(['arm-none-eabi-nm', 'pokeemerald.elf'], text=True).splitlines():
    fields = line.split()
    if len(fields) == 3:
        symbols[fields[2]] = int(fields[0], 16)

cpu = Uc(UC_ARCH_ARM, UC_MODE_THUMB)
cpu.mem_map(0x02000000, 0x40000)
cpu.mem_map(0x03000000, 0x8000)
cpu.mem_map(0x04000000, 0x1000)
cpu.mem_map(0x08000000, 0x2000000)
cpu.mem_write(0x08000000, Path('pokeemerald.gba').read_bytes())
cpu.mem_map(0x0a000000, 0x2000000)
cpu.mem_write(0x0a000000, Path('pokeemerald.gba').read_bytes())
for line in check_output(['arm-none-eabi-objdump', '-h', 'pokeemerald.elf'], text=True).splitlines():
    fields = line.split()
    if len(fields) > 4 and fields[1] in ('.iwram', '.ewram'):
        size, dest, source = [int(x, 16) for x in fields[2:5]]
        cpu.mem_write(dest, bytes(cpu.mem_read(source, size)))
blank = b'\xff' * 131072
flash = bytearray(blank)


def hardware(cpu, address, size, name):
    a, b, c, d = [cpu.reg_read(UC_ARM_REG_R0 + i) for i in range(4)]
    if name == 'ReadFlash':
        cpu.mem_write(c, bytes(flash[a*4096+b:a*4096+b+d]))
    elif name == 'ProgramFlashSectorAndVerify':
        flash[a*4096:(a+1)*4096] = cpu.mem_read(b, 4096)
    elif name in ('CpuSet', 'CpuFastSet'):
        unit = 4 if name == 'CpuFastSet' or c & (1 << 26) else 2
        count = c & 0x1fffff
        repeat = bool(c & (1 << 24))
        data = bytes(cpu.mem_read(a, unit if repeat else unit * count))
        cpu.mem_write(b, data * count if repeat else data)
    cpu.reg_write(UC_ARM_REG_R0, 0)
    cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))


for name in ('ReadFlash', 'ProgramFlashSectorAndVerify', 'CpuSet', 'CpuFastSet', 'RtcReset'):
    cpu.hook_add(UC_HOOK_CODE, hardware, name, symbols[name], symbols[name])


def call(name, *args):
    stop = 0x03007ff0
    cpu.reg_write(UC_ARM_REG_SP, 0x03007e00)
    cpu.reg_write(UC_ARM_REG_LR, stop | 1)
    for i, arg in enumerate(args):
        cpu.reg_write(UC_ARM_REG_R0 + i, arg)
    cpu.emu_start(symbols[name] | 1, stop, count=10000000)
    assert cpu.reg_read(UC_ARM_REG_PC) == stop, name
    return cpu.reg_read(UC_ARM_REG_R0)


cpu.mem_write(symbols['gFlashMemoryPresent'], pack('<I', 1))
call('InitHeap', symbols['gHeap'], 115968)
call('SetSaveBlocksPointers', 0)

EMPTY, OK, DAMAGED, UNSUPPORTED, RECOVERED = 0, 1, 2, 3, 255
FORMAT, MODE = 0x40FB, 0x40FC
SECTOR = 4096
SLOT = 14 * SECTOR


def reload_fixture(expected):
    before = bytes(flash)
    call('ClearSav1')
    call('Save_ResetSaveCounters')
    assert call('LoadGameSave', 0) == expected
    if expected in (DAMAGED, UNSUPPORTED):
        assert call('TrySavingData', 0) == 255
        assert call('TrySavingData', 4) == 255
    assert flash == before


def sector_offset(slot, logical_id):
    for start in range(slot * SLOT, (slot + 1) * SLOT, SECTOR):
        if unpack_from('<H', flash, start + 4084)[0] == logical_id:
            return start
    raise AssertionError(logical_id)


reload_fixture(EMPTY)
call('NewGameInitData')
assert call('VarGet', FORMAT) == 0x4552
assert call('GetRuneMode') == 0
assert not call('ConfirmRuneMode', 0)
assert not call('ConfirmRuneMode', 4)
assert call('GetRuneTrainer', 1, 1)
assert not call('GetRuneTrainer', 1, 3)
for mode in range(4):
    if mode:
        call('NewGameInitData')
        assert call('GetRuneMode') == 0
        assert call('ConfirmRuneMode', mode)
    call('VarSet', 0x40FA, 0x1234)
    call('SetTrainerFlag', 5)
    assert call('TrySavingData', 0) == OK
    reload_fixture(OK)
    assert call('GetRuneMode') == mode
    if mode:
        assert not call('ConfirmRuneMode', mode % 3 + 1)
        assert call('GetRuneMode') == mode
    assert call('VarGet', 0x40FA) == 0x1234
    assert call('HasTrainerBeenFought', 5)

# Four writes leave the latest generation in slot zero and a backup in slot one.
good = bytes(flash)
start = sector_offset(0, 2)
for magic, value in [(0, 0), (0x4552, 1), (0x4552, 0x201), (0x4552, 0x104)]:
    flash[:] = good
    pack_into('<HH', flash, start + 5522 - 3968, magic, value)
    # Recalculate the main checksum to isolate semantic rejection.
    total = sum(unpack_from('<992I', flash, start)) & 0xffffffff
    pack_into('<H', flash, start + 4086, (total + (total >> 16)) & 0xffff)
    reload_fixture(UNSUPPORTED)

for offset in (5524 - 3968, 4084, 4088, 4092):
    flash[:] = good
    flash[start + offset] ^= 0x80
    reload_fixture(RECOVERED)
    assert call('GetRuneMode') == 2
    flash[SLOT:2*SLOT] = blank[SLOT:2*SLOT]
    reload_fixture(DAMAGED)

flash[:] = blank
flash[0] = 0
reload_fixture(DAMAGED)
flash[:] = good
flash[sector_offset(0, 0) + 3968] ^= 1
reload_fixture(OK)  # Block 3 is outside this checksum.
assert call('GetRuneMode') == 3
call('VarSet', MODE, 0xffff)
before = bytes(flash)
assert call('TrySavingData', 0) == 255
assert flash == before

# Main menu window 7 is 26 by 4 tiles, with room for two normal lines.
call('SetDefaultFontsPointer')
for message in ('sRuneDamaged', 'sRuneUnsupported'):
    address = symbols[message]
    assert call('GetStringWidth', 1, address, 0) <= 208
    assert bytes(cpu.mem_read(address, 128)).split(b'\xff')[0].count(b'\xfe') == 1
print('Eternal Rune flash and message checks passed')
