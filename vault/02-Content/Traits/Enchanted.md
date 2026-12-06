# Enchanted

Tags: #Traits

- **Name**: Enchanted
- **Rarity / Tier**: Legendary
- **Roll Weight / Chance**: Weight `3.8` (`3.80%` roll chance)
- **Effect**: +60% Luck, +25% Income
  - `IncomeBonus`: +25%
  - `LuckBonus`: +60%
  - `RangeBonus`: +8%
  - `MutationBonus`: +8%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
