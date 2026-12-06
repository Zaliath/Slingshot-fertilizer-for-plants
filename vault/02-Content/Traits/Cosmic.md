# Cosmic

Tags: #Traits

- **Name**: Cosmic
- **Rarity / Tier**: Secret
- **Roll Weight / Chance**: Weight `0.2` (`0.20%` roll chance)
- **Effect**: +300% Income, +75% Mutate
  - `IncomeBonus`: +300%
  - `LuckBonus`: +220%
  - `RangeBonus`: +40%
  - `MutationBonus`: +75%
- **How obtained**: Rolled as a player-level `ActiveTrait` at `Workspace.TraitRerollPlace` (`$500` per roll; Mythic pity at 100 rolls, Secret pity at 500 rolls; Auto-Roll requires the `AutoTraitRoll` GamePass).
- **Status**: built
- **Studio path**: `ReplicatedStorage.Config.RarityConfig` · `ServerScriptService.Server.TraitService`
- **Notes**: Applied in `DataService.ComputePlayerLuck` (`LuckBonus`), `DataService.ComputePlayerRange` (`RangeBonus`), and `SlingshotService.rollMutation` (`MutationBonus`). Also boosts Big/Giant size roll weight by `1.8x` (`RangeBonus >= 0.4`). Note: `DataService.ComputePlantIncomePerSec` currently sets `traitMult = 1` (does not yet read `IncomeBonus`).
