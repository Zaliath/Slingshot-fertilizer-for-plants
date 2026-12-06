# Void

Tags: #Mutations

- **Name**: Void
- **Multiplier**: 15x (applies to both Cash/s and Sell Value)
- **Chance / Weight**: Weight `0.8` out of `100` (`0.8%` share when a mutation triggers; base mutation trigger chance is `14% + Fertilizer.MutationBonus + Trait.MutationBonus + 30% if Super Launch`, capped at `90%`)
- **Rarity Display Odds Factor**: 1500x (`SlingshotService.MUTATION_ODDS_FACTOR`)
- **Visual**:
  - Bloom Color: `#7D37D7` (`RGB(125, 55, 215)`)
  - Stem Color: `#2D194B` (`RGB(45, 25, 75)`)
  - Material: `Enum.Material.Neon`
  - Reflectance: Default (unchanged)
  - Particle Sparkle (`MutationSparkle`): `#BE69FF` (`RGB(190, 105, 255)`)
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.MutationsConfig` · `ReplicatedStorage.Shared.PlantVisuals`
- **Notes**: Applied visually by `PlantVisuals.ApplyToModel`. Triggers rare catch cutscene.
