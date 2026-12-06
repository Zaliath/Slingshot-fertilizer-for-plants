# Blooming

Tags: #Traits

- **Name**: Blooming
- **Rarity / Tier**: Rare
- **Roll Weight / Chance**: Weight `6.5` (`6.50%` roll chance)
- **Effect**: +22% Luck, +8% Income
  - `IncomeBonus`: +8%
  - `LuckBonus`: +22%
  - `RangeBonus`: +0%
  - `MutationBonus`: +0%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
