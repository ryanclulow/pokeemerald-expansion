#ifndef GUARD_ETERNAL_RUNE_H
#define GUARD_ETERNAL_RUNE_H

#if !IS_FRLG
enum RuneMode
{
    RUNE_UNSET = 0,
    RUNE_NORMAL = 1,
    RUNE_DIFFICULT = 2,
    RUNE_EXPERT = 3,
    RUNE_INVALID = 0xFF,
};

void InitRuneState(void);
enum RuneMode GetRuneMode(void);
bool32 ConfirmRuneMode(u32 mode);

struct Trainer;
// Pass a regular trainer ID or TRAINER_PARTNER(id). Missing rows block entry.
const struct Trainer *GetRuneTrainer(u32 trainerId, u32 mode);
#endif

#endif
