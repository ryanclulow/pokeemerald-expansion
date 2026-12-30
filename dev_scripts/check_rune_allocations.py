"""Check literal allocations in tracked sources. Review computed operands separately."""
import re
import subprocess
from pathlib import Path

variables = Path("include/constants/vars.h").read_text()
for name, number in (("VAR_ER_FORMAT", 0x40FB), ("VAR_ER_MODE", 0x40FC)):
    definitions = re.findall(
        rf"^#define\s+(\w+)\s+(?:0x{number:X}|{number})\b", variables, re.M | re.I
    )
    assert definitions == [name], (name, definitions)

# Catch raw scripts, old aliases, alternate decimal spellings and config bindings.
result = subprocess.run(
    ["git", "grep", "-inE",
     r"0x40f[bc]|\b1663[56]\b|VAR_ER_(FORMAT|MODE)|VARS_START\s*\+\s*(0xf[bc]|25[12])\b",
     "--", "asm", "data", "include", "src", "test", "tools",
     ":!include/constants/vars.h", ":!include/constants/vars_frlg.h",
     ":!src/eternal_rune.c", ":!test/eternal_rune.c"],
    text=True, capture_output=True,
)
assert result.returncode == 1, result.stdout or result.stderr

opponents = Path("include/constants/opponents.h").read_text()
ids = [int(n) for n in re.findall(r"^#define TRAINER_\w+\s+(\d+)\b", opponents, re.M)]
assert sorted(ids) == list(range(855)), "Review trainer ID changes and defeat capacity"
flags = Path("include/constants/flags.h").read_text()
assert re.search(r"^#define TRAINER_FLAGS_START\s+0x500\b", flags, re.M)
assert re.search(r"^#define MAX_TRAINERS_COUNT_EMERALD\s+864\b", opponents, re.M)
print("Eternal Rune allocation checks passed")
