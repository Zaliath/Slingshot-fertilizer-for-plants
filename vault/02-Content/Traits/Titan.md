# Titan

Tags: #Traits

- **Name**: Titan
- **Rarity / Tier**: Mythic
- **Roll Weight / Chance**: Weight `1.0` (`1.00%` roll chance)
- **Effect**: +50% Reach, +85% Income
  - `IncomeBonus`: +85%
  - `LuckBonus`: +50%
  - `RangeBonus`: +50%
  - `MutationBonus`: +20%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Also boosts Big/Giant size roll weight by `1.8x` (`RangeBonus >= 0.4`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
