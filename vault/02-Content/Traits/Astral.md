# Astral

Tags: #Traits

- **Name**: Astral
- **Rarity / Tier**: Secret
- **Roll Weight / Chance**: Weight `0.3` (`0.30%` roll chance)
- **Effect**: +220% Income, +160% Luck
  - `IncomeBonus`: +220%
  - `LuckBonus`: +160%
  - `RangeBonus`: +30%
  - `MutationBonus`: +40%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
