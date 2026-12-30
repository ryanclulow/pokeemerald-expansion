# Feature feasibility • Emerald baseline

[Capacity evidence](CAPACITY.md) · [Risk register](TECHNICAL_REQUIREMENTS.md) · [Milestones](ROADMAP.md)

**Present** means a relevant engine path exists. **Configure** requires data, scripts or switches. **Custom** requires new logic or integration. **High** means cross-system work or material risk to persistence, content size or progression. Medium and low describe relative engineering effort, not dates. None of these ratings certifies a finished Eternal Rune feature. ROM and save impacts are incremental estimates. “Existing” means reuse is plausible, subject to measurement. Paths starting with a C filename are under src/. M is the recommended milestone.

| Feature | Baseline evidence and support | Work and dependency | Complexity / main risk | ROM / saved state | M |
| --- | --- | --- | --- | --- | --- |
| Generations I–IX | Present, include/config/species_enabled.h enables all nine | Reconcile National orders, families and regional display | Medium, completion holes | Tables already linked / dex masks | 3–5 |
| Regional forms | Present, P_REGIONAL_FORMS and data/pokemon/form_species_tables.h | Author location and evolution conditions | Medium, wrong defaults | Form art mostly linked / form IDs | 4–8 |
| Modern battle mechanics | Configure, include/config/battle.h and pokemon.h use GEN_LATEST for terrain, snow, stats and learnsets | Pin coherent rules and regression fixtures | Medium, mixed generations | Mostly existing / minimal | 3 |
| Mega Evolution | Configure, battle_gimmick.c and data/pokemon/form_change_tables.h include standard Absolite and a different Z variant | Verify access between Gyms 5 and 6, AI and ordinary Absol entry, test reversion | Medium, wrong form or early unlock | Existing assets / key item and flags | 3,7 |
| Starter choice | Custom, starter_choose.c defaults to Hoenn trio, VAR_STARTER_MON uses legacy indices | New mapping, level-5 gift, partner lookup, block alternate gifts | Medium, inherited rival logic | UI and tables / permanent choice and receipt | 3 |
| Story evolutions | Custom, pokemon.c GetEvolutionTargetSpecies and include/constants/pokemon.h | Require chapter, level and item together, test alternate triggers and delayed evolution | High, bypass or missed move | Small code and data / unlock flags | 3,6 |
| Unique items | Custom, item.c, item_use.c and data/items.h include scrolls | Author solar, lunar and Core entries with recovery and atomic use | High, loss or reuse | Labels, icons / pocket, issued and consumed state | 3,6 |
| Silvally | Present, form_change_tables.h contains RKS hold changes, include/constants/items.h has 17 Memories | Distribute all, verify Multi-Attack after swap and removal | Medium, stale form | Existing / held and bag items | 6 |
| Difficulty persistence | Configure plus custom UI, difficulty.c and include/config/battle.h | Bind nonzero audited variable after new-game init and map three labels | High, unset zero selects Easy when bound | Menu / versioned mode | 3 |
| Trainer variants | Configure, data/trainers.party and difficulty.c | Generate each tier, forbid unnoticed Normal fallback on bosses | Medium, party lookup and nine spare IDs | Party rows / share defeat bit by identity | 3–7 |
| Advanced AI | Configure, battle_ai_main.c and battle_ai_switch.c | Test flags, switches, priority and setup with actual parties | High, bad decisions or slow turns | Logic and test data / existing | 3–7 |
| Solo evolutions | Mixed, item_use.c and species_info/gen_1_families.h include Linking Cord | Audit conditional evolutions and implement missing solo paths | Medium, trade-only branches | Conditions and items / inventory | 3–6 |
| Aevora | Configure and author, data/maps, data/layouts, fieldmap.c, tools/mapjson | Map graph, tilesets, warps, spawn, Fly and healing | High, asset volume and invalid saves | Large maps and art / locations and gates | 4–7 |
| Scripted rescue | Custom, battle_setup.c, battle_controller_wally.c and script.c supply battle and staged-control precedents | Prototype noninteractive Finn scene before player owns a Pokémon | High, empty party and whiteout | Scene and effects / completion flag | 4 |
| Companions | Custom, event_data.c, script.c and difficulty.c | Separate states for Ash, Cade and Luca derived from choice | Medium, sequence breaks | Dialogue and parties / chapter vars | 3–8 |
| Quests | Configure scripts, custom log if approved, script.c and script_menu.c | Define dependencies, rewards and re-entry | Medium, duplicate grants | Text and UI / packed progress | 4–8 |
| The Hollow | Custom content, fieldmap.c, overworld.c and data/maps | Six connected biomes, restoration and shortcuts after League | High, tilesets and state | Large assets / persistent objectives | 8 |
| Echo Trial | Custom, pokemon.c, pokemon_storage_system.c and party_menu.c offer data access and move handling | Identify original in party or PC, confirm conversion, preserve and reconcile data | High, clone, lost identity or illegal moves | Battle and UI / durable eligibility and redemption | 8 |
| Eternyx | Custom, include/constants/species.h, pokedex.c and data/pokemon/species_info.h | Register unique species, dex, cry, learnsets and palettes after capacity check | High, ID and dex migration | Art and tables / caught, seen and event state | 8 |
| Eternal Rune | Custom data, data/moves_info.h and battle_script_commands.c | Use standard damage and secondary effect, add animation, test reminder | Medium, ID range or effect mismatch | Animation and text / move slot | 8 |
| Art and cries | Existing pipeline, graphics/pokemon, sound/direct_sound_data.inc, sprite.c | Produce original art and cry, check compression, credits and palettes | High, production and memory | Measure compressed deltas / none expected | 4,8 |
| Guardian trial | Custom, battle_setup.c and battle_script_commands.c have battle type and ball checks | Lock capture on every path, restore on loss and clear restrictions | High, quick-ball bypass or lockout | Battle logic / trial and restoration flags | 8 |
| Capture retry | Custom, wild_encounter.c, battle_setup.c and event_data.c | Re-enter after KO, flee, no balls and reload, prevent duplicate including full PC | High, persistence and shiny fairness | Encounter script / durable eligibility and capture | 8 |
| Second credits | Custom, credits.c and hall_of_fame.c | Separate entry from first championship and branch on capture state | High, unintended reset or second induction | Scenes and audio / ending and return point | 8 |
| Gym and League rematches | Partial, gym_leader_rematch.c and data/trainers.party | Gate upgraded parties by Hollow progress without corrupting first wins | Medium, ID pressure | Parties and text / unlocks and repeat state | 9 |
| Secret boss | Configure, include/constants/pokemon.h MAX_LEVEL 100, trainer.c | Decide identity, team and reward, verify all modes | Medium, AI and reward duplication | Graphics and party / victory flag | 9 |
| New Game Plus | Custom, new_game.c resets state and save.c rotates backups | Versioned allowlist, preview, confirm, corruption recovery and exclusivity tests | High, irreversible loss | UI and reset logic / persistence budget unknown | 9 |
| Manual Nuzlocke | Configure, wild_encounter.c and include/config/caps.h | Distinct location labels, fair encounter access, automation separate | Medium, ambiguous encounter boundaries | Tables / none unless automated | 4 |
| Monotype | Content, data/wild_encounters.json | Validate early usable types and full-game paths | Medium, type drought | Encounter edits / none required | 4–7 |
| Quality of life | Partial, move_relearner.c, include/config/item.h and caps.h | Select training, reminder and travel options after XP trials | Medium, bypass or overlevelling | UI and scripts / options | 3–6 |
| Cosmetic rewards | Custom, sprite.c, palette.c and event_object_movement.c | Prototype cap across travel poses or review item-only alternative | High for wearable, palette conflicts | Multiple frames / unlock and selection | 9 |

## Cross-system limits

The Emerald difficulty enum is Easy, Normal, Hard plus a testing-only entry. `B_VAR_DIFFICULTY` defaults to zero and returns Normal. Once enabled, a zero-filled variable instead reads Easy. Missing trainer variants explicitly fall back to Normal. The [Task 003 plan](TASK_003.md) treats these as separate tests. `B_VAR_NO_BAG_USE` is unbound. Existing coarse restrictions do not specify a partial healing limit. `B_EXP_CAP_TYPE` and level caps are off. `I_EXP_SHARE_FLAG` is zero and the item uses Gen 5 mode. These defaults do not implement the approved settings.

The victory-catch flags in include/config/battle.h prompt after defeat. They do not themselves implement the separate, optional, retryable Eternyx encounter. The standard tutorial controller is likewise only a precedent. Test the scripted rescue without routing through an ordinary tutorial. Inspect release-specific switches and test overrides separately before shipping.

## Gaps against the final approvals

- **Shiny encounters** — include/constants/pokemon.h defines SHINY_ODDS as 8. For a uniform 16-bit value the strict comparison in src/pokemon.c gives 8/65,536 (1 in 8,192) per unmodified roll. The target requires 32 qualifying values. Before changing it, enumerate the comparison domain, check stored shinyModifier interpretation across versions, forced outcomes, Charm, lure, fishing, DexNav and static encounters including Eternyx. This is source arithmetic, not a measured encounter rate.
- **Battle and XP** — Verify the locked mode and trainer variant separately from battle style, healing counters, AI flags, cap handling and switchable party XP. Test the [proposed boundary cases](DIFFICULTY_SETTINGS.md) before treating any hook as sufficient. Track transient counters separately from saved preferences.
- **Field access** — Audit src/field_control_avatar.c and src/party_menu.c for obstacle and menu checks. Verify compatibility independently from learned moves. Budget text, permissions and script changes. Test gated routes in both directions and missing-condition prompts before expanding the map.
