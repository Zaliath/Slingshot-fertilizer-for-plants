# Solar

Tags: #Traits

- **Name**: Solar
- **Rarity / Tier**: Mythic
- **Roll Weight / Chance**: Weight `1.3` (`1.30%` roll chance)
- **Effect**: +110% Income, +90% Luck
  - `IncomeBonus`: +110%
  - `LuckBonus`: +90%
  - `RangeBonus`: +15%
  - `MutationBonus`: +15%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
