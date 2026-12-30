#include "global.h"
#include "test/test.h"
#include "battle_setup.h"
#include "eternal_rune.h"
#include "event_data.h"

#if !IS_FRLG
TEST("Eternal Rune locks one confirmed mode across map resets")
{
    for (u32 mode = RUNE_NORMAL; mode <= RUNE_EXPERT; mode++)
    {
        InitEventData();
        EXPECT_EQ(GetRuneMode(), RUNE_INVALID);
        InitRuneState();
        EXPECT_EQ(GetRuneMode(), RUNE_UNSET);
        EXPECT(!ConfirmRuneMode(RUNE_UNSET));
        EXPECT(!ConfirmRuneMode(0x101));
        EXPECT(ConfirmRuneMode(mode));
        ClearTempFieldEventData();
        for (u32 other = RUNE_NORMAL; other <= RUNE_EXPERT; other++)
            EXPECT(!ConfirmRuneMode(other));
        EXPECT_EQ(GetRuneMode(), mode);
    }
    VarSet(VAR_ER_MODE, 0x104);
    EXPECT_EQ(GetRuneMode(), RUNE_INVALID);
    EXPECT(!ConfirmRuneMode(RUNE_NORMAL));
}

TEST("Eternal Rune selects exact trainer and partner rows with one defeat flag")
{
    // Existing test/battle/trainer_control.party fixture 5 has three distinct parties.
    const u32 id = 5;
    const u32 partner = TRAINER_PARTNER(PARTNER_STEVEN);
    const u32 rows[] = {DIFFICULTY_NORMAL, DIFFICULTY_EASY, DIFFICULTY_HARD};
    const u32 levels[] = {50, 1, 99};

    SetTrainerFlag(id);
    for (u32 i = 0; i < ARRAY_COUNT(rows); i++)
    {
        const struct Trainer *trainer = GetRuneTrainer(id, i + 1);
        EXPECT(trainer == &gTrainers[rows[i]][id]);
        EXPECT_EQ(trainer->party[0].lvl, levels[i]);
        EXPECT(GetRuneTrainer(partner, i + 1) == &gBattlePartners[rows[i]][PARTNER_STEVEN]);
        EXPECT(HasTrainerBeenFought(id));
        EXPECT(!HasTrainerBeenFought(id + 1));
    }
    ClearTrainerFlag(id);
    EXPECT(!HasTrainerBeenFought(id));
}

TEST("Eternal Rune refuses missing variants and invalid identities")
{
    EXPECT(GetRuneTrainer(1, RUNE_NORMAL) != NULL);
    EXPECT(GetRuneTrainer(1, RUNE_DIFFICULT) == NULL);
    EXPECT(GetRuneTrainer(1, RUNE_EXPERT) == NULL);
    EXPECT(GetRuneTrainer(5, RUNE_UNSET) == NULL);
    EXPECT(GetRuneTrainer(5, RUNE_INVALID) == NULL);
    EXPECT(GetRuneTrainer(TRAINER_NONE, RUNE_NORMAL) == NULL);
    EXPECT(GetRuneTrainer(TRAINERS_COUNT, RUNE_NORMAL) == NULL);
    EXPECT(GetRuneTrainer(TRAINER_PARTNER(PARTNER_NONE), RUNE_NORMAL) == NULL);
    EXPECT(GetRuneTrainer(TRAINER_PARTNER(PARTNER_COUNT), RUNE_NORMAL) == NULL);
    EXPECT(GetRuneTrainer(0x10005, RUNE_NORMAL) == NULL);
}
#endif
