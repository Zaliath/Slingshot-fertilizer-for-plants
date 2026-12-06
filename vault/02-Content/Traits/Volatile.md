# Volatile

Tags: #Traits

- **Name**: Volatile
- **Rarity / Tier**: Legendary
- **Roll Weight / Chance**: Weight `3.0` (`3.00%` roll chance)
- **Effect**: +35% Reach, +35% Luck
  - `IncomeBonus`: +20%
  - `LuckBonus`: +35%
  - `RangeBonus`: +35%
  - `MutationBonus`: +10%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
