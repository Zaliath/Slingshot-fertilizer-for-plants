# Crystal

Tags: #Mutations

- **Name**: Crystal
- **Multiplier**: 3x (applies to both Cash/s and Sell Value)
- **Chance / Weight**: Weight `24` out of `100` (`24%` share when a mutation triggers; base mutation trigger chance is `14% + Fertilizer.MutationBonus + Trait.MutationBonus + 30% if Super Launch`, capped at `90%`)
- **Rarity Display Odds Factor**: 22x (`SlingshotService.MUTATION_ODDS_FACTOR`)
- **Visual**:
  - Bloom Color: `#82EBFF` (`RGB(130, 235, 255)`)
  - Stem Color: `#55B9E1` (`RGB(85, 185, 225)`)
  - Material: `Enum.Material.Glass`
  - Reflectance: 0.35
  - Particle Sparkle (`MutationSparkle`): `#AFF5FF` (`RGB(175, 245, 255)`)
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.MutationsConfig` · `ReplicatedStorage.Shared.PlantVisuals`
- **Notes**: Applied visually by `PlantVisuals.ApplyToModel`.
