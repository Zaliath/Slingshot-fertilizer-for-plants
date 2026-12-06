# Neon

Tags: #Mutations

- **Name**: Neon
- **Multiplier**: 4x (applies to both Cash/s and Sell Value)
- **Chance / Weight**: Weight `12` out of `100` (`12%` share when a mutation triggers; base mutation trigger chance is `14% + Fertilizer.MutationBonus + Trait.MutationBonus + 30% if Super Launch`, capped at `90%`)
- **Rarity Display Odds Factor**: 50x (`SlingshotService.MUTATION_ODDS_FACTOR`)
- **Visual**:
  - Bloom Color: `#46FF91` (`RGB(70, 255, 145)`)
  - Stem Color: `#32D26E` (`RGB(50, 210, 110)`)
  - Material: `Enum.Material.Neon`
  - Reflectance: Default (unchanged)
  - Particle Sparkle (`MutationSparkle`): `#73FFAF` (`RGB(115, 255, 175)`)
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.MutationsConfig` · `ReplicatedStorage.Shared.PlantVisuals`
- **Notes**: Applied visually by `PlantVisuals.ApplyToModel`.
