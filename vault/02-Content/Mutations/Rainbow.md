# Rainbow

Tags: #Mutations

- **Name**: Rainbow
- **Multiplier**: 10x (applies to both Cash/s and Sell Value)
- **Chance / Weight**: Weight `2.2` out of `100` (`2.2%` share when a mutation triggers; base mutation trigger chance is `14% + Fertilizer.MutationBonus + Trait.MutationBonus + 30% if Super Launch`, capped at `90%`)
- **Rarity Display Odds Factor**: 450x (`SlingshotService.MUTATION_ODDS_FACTOR`)
- **Visual**:
  - Bloom Color: `#FF78EB` (`RGB(255, 120, 235)`)
  - Stem Color: `#78F5D7` (`RGB(120, 245, 215)`)
  - Material: `Enum.Material.Neon`
  - Reflectance: Default (unchanged)
  - Particle Sparkle (`MutationSparkle`): `#FFB9F5` (`RGB(255, 185, 245)`)
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.MutationsConfig` · `ReplicatedStorage.Shared.PlantVisuals`
- **Notes**: Applied visually by `PlantVisuals.ApplyToModel`. Triggers rare catch cutscene.
