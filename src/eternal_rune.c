#include "global.h"
#include "eternal_rune.h"
#include "data.h"
#include "event_data.h"

#if !IS_FRLG
#define RUNE_FORMAT 0x4552
#define RUNE_VERSION 1

STATIC_ASSERT(VAR_ER_FORMAT > TEMP_VARS_END && VAR_ER_MODE <= VARS_END
           && VAR_ER_FORMAT < VAR_ER_MODE, RunePersistentVars);
STATIC_ASSERT(TRAINERS_COUNT <= MAX_TRAINERS_COUNT && SYSTEM_FLAGS == 0x860, RuneTrainerRange);

void InitRuneState(void)
{
    VarSet(VAR_ER_FORMAT, RUNE_FORMAT);
    VarSet(VAR_ER_MODE, (RUNE_VERSION << 8) | RUNE_UNSET);
}

enum RuneMode GetRuneMode(void)
{
    u16 value = VarGet(VAR_ER_MODE);
    u8 mode = value & 0xFF;

    if (VarGet(VAR_ER_FORMAT) != RUNE_FORMAT || (value >> 8) != RUNE_VERSION || mode > RUNE_EXPERT)
        return RUNE_INVALID;
    return mode;
}

bool32 ConfirmRuneMode(u32 mode)
{
    if (mode < RUNE_NORMAL || mode > RUNE_EXPERT || GetRuneMode() != RUNE_UNSET)
        return FALSE;
    return VarSet(VAR_ER_MODE, (RUNE_VERSION << 8) | mode);
}

const struct Trainer *GetRuneTrainer(u32 trainerId, u32 mode)
{
    const struct Trainer *trainer;
    enum DifficultyLevel row;

    // Row names are generator keys only. Never use row order for policy.
    switch (mode)
    {
    case RUNE_NORMAL:
        row = DIFFICULTY_NORMAL;
        break;
    case RUNE_DIFFICULT:
        row = DIFFICULTY_EASY;
        break;
    case RUNE_EXPERT:
        row = DIFFICULTY_HARD;
        break;
    default:
        return NULL;
    }

    if (trainerId > TRAINER_NONE && trainerId < TRAINERS_COUNT)
        trainer = &gTrainers[row][trainerId];
    else if (trainerId > TRAINER_PARTNER(PARTNER_NONE) && trainerId < TRAINER_PARTNER(PARTNER_COUNT))
        trainer = &gBattlePartners[row][trainerId - TRAINER_PARTNER(PARTNER_NONE)];
    else
        return NULL;

    if (trainer->party == NULL || trainer->partySize == 0 || trainer->partySize > PARTY_SIZE)
        return NULL;
    return trainer;
}
#endif
