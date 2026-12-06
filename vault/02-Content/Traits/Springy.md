# Springy

Tags: #Traits

- **Name**: Springy
- **Rarity / Tier**: Rare
- **Roll Weight / Chance**: Weight `6.0` (`6.00%` roll chance)
- **Effect**: +18% Reach, +5% Income
  - `IncomeBonus`: +5%
  - `LuckBonus`: +0%
  - `RangeBonus`: +18%
  - `MutationBonus`: +0%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
