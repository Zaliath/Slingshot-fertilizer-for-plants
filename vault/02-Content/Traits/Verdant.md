# Verdant

Tags: #Traits

- **Name**: Verdant
- **Rarity / Tier**: Rare
- **Roll Weight / Chance**: Weight `5.0` (`5.00%` roll chance)
- **Effect**: +25% Income, +4% Mutate
  - `IncomeBonus`: +25%
  - `LuckBonus`: +8%
  - `RangeBonus`: +0%
  - `MutationBonus`: +4%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
