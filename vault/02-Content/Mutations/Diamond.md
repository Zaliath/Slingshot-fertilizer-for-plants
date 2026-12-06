# Diamond

Tags: #Mutations

- **Name**: Diamond
- **Multiplier**: 6x (applies to both Cash/s and Sell Value)
- **Chance / Weight**: Weight `6` out of `100` (`6%` share when a mutation triggers; base mutation trigger chance is `14% + Fertilizer.MutationBonus + Trait.MutationBonus + 30% if Super Launch`, capped at `90%`)
- **Rarity Display Odds Factor**: 120x (`SlingshotService.MUTATION_ODDS_FACTOR`)
- **Visual**:
  - Bloom Color: `#91D2FF` (`RGB(145, 210, 255)`)
  - Stem Color: `#64AFF5` (`RGB(100, 175, 245)`)
  - Material: `Enum.Material.Foil`
  - Reflectance: 0.45
  - Particle Sparkle (`MutationSparkle`): `#DCF5FF` (`RGB(220, 245, 255)`)
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.MutationsConfig` · `ReplicatedStorage.Shared.PlantVisuals`
- **Notes**: Applied visually by `PlantVisuals.ApplyToModel`. Triggers rare catch cutscene.
