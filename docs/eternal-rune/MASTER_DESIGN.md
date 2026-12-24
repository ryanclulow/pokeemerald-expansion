
# POKÉMON ETERNAL RUNE
## Master Development & Design Document

**Region:** Aevora  
**Project status:** In Development  
**Engine:** pokeemerald-expansion  
**Development branch:** eternal-rune-dev  
**Target platform:** Game Boy Advance  

---

# 1. PROJECT OVERVIEW

## 1.1 Game Concept

Pokémon Eternal Rune is a large-scale Pokémon fan-game set in the original Aevora Region.

The game aims to combine the atmosphere and presentation of traditional Game Boy Advance Pokémon games with the expanded features, quality-of-life improvements and gameplay possibilities of modern Pokémon titles.

The experience will feature an original region, original characters, a substantial storyline, a carefully selected regional Pokédex, legendary Pokémon encounters and an extensive post-game adventure.

The central mystery revolves around an ancient source of energy known as Ancient Power, a vanished civilisation and a hidden underground ecosystem known as The Hollow.

## 1.2 Core Design Goals

- Preserve the traditional Pokémon adventure experience.
- Use a classic GBA visual style.
- Create a large, interconnected region with varied environments.
- Deliver an engaging story with meaningful character development.
- Include Pokémon from Generations I–IX, with selected regional variants.
- Provide eight gyms, an Elite Four and a Champion.
- Make the game enjoyable across multiple playthroughs.
- Include a substantial underground post-game adventure.
- Provide meaningful difficulty options.
- Avoid unnecessary grinding and frustrating mechanics.
- Ensure trade evolutions can be completed in a solo playthrough.

## 1.3 World Structure

The game takes place primarily across one large surface region, Aevora.

The surface adventure leads through eight gym challenges and eventually uncovers the mystery of an ancient civilisation.

The Hollow is a vast underground ecosystem concealed beneath Aevora. It becomes a major explorable destination during the later story and post-game.

The Hollow should feel like a second adventure rather than a collection of ordinary caves.

## 1.4 Scope and Ambition

The intended experience is a substantial Pokémon adventure, with a target of approximately 50–100 hours across the main story and optional content.

This is an ambition rather than a guaranteed playtime. Final scope will depend on what can be implemented reliably within the engine.

---

# 2. PROJECT STATUS

## 2.1 Technical Foundations

- [x] pokeemerald-expansion repository established.
- [x] Git development branch created: eternal-rune-dev.
- [x] Baseline ROM successfully compiled.
- [x] Original baseline ROM preserved.
- [x] Documentation directory created.
- [ ] Master Design document populated.
- [ ] First custom game changes implemented.
- [ ] First custom Aevora map created.
- [ ] First playable custom introduction.

## 2.2 Development Principles

1. Preserve a known-working baseline.
2. Make changes on the development branch.
3. Build and test regularly.
4. Keep documentation updated as decisions are made.
5. Avoid making several unrelated changes before testing.
6. Maintain backups of important milestones.
