# Prismatic

Tags: #Traits

- **Name**: Prismatic
- **Rarity / Tier**: Mythic
- **Roll Weight / Chance**: Weight `1.2` (`1.20%` roll chance)
- **Effect**: +50% Mutate, +75% Income
  - `IncomeBonus`: +75%
  - `LuckBonus`: +70%
  - `RangeBonus`: +10%
  - `MutationBonus`: +50%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
