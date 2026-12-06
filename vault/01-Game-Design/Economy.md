# Economy
- **Currencies**:
  - **Cash**: Primary soft currency (`leaderstats.Cash`), starting at `$250` (`GameConfig.StartingCash`).
  - **Super Launches**: Consumable launch charges (`FreeSuperLaunches`, default `0`; purchased via `SuperLaunch` DevProduct or granted by admin/events).

- **Launch & RNG Formulas** (`SlingshotService` & `DataService`):
  - **Power Bar**: `SUPER!` = `2.0x`; `|pos - 0.5| <= 0.04` -> `PERFECT!` (`1.50x`); `<= 0.10` -> `GREAT!` (`1.25x`); `<= 0.22` -> `GOOD` (`1.00x`); `<= 0.36` -> `OKAY` (`0.75x`); else `WEAK` (`0.50x`). Sweet spot threshold in `GameConfig`: `0.84`.
  - **Launch Range (studs)**: `floor(Slingshot.Reach * (1 + Trait.RangeBonus))`. Land distance: `clamp(reach * min(powerMult, 1.35) * (isSuper ? 1.25 : 1.0), 40, 11420)`.
  - **Total Luck**: `Fertilizer.LuckMultiplier * (1 + Trait.LuckBonus) * (DoubleLuckPass ? 2 : 1) * ServerLuckBoost * powerMult * (isSuper ? 2.5 : 1.0)`.
  - **Plant Tier Weights**: Tier 1 = `68`, Tier 2 = `25 * (1 + (luck - 1) * 0.45)`, Tier 3 = `7 * (1 + (luck - 1) * 0.85)`.
  - **Mutation Trigger Chance**: `clamp(0.14 + Fertilizer.MutationBonus + Trait.MutationBonus + (isSuper ? 0.30 : 0), 0, 0.90)`.
  - **Size Weights**: `Small` 15, `Normal` 67, `Big` 14, `Giant` 4 (`Big`/`Giant` boosted `1.8x` when `Trait.RangeBonus >= 0.4`).

- **Prices / Scaling**:
  - **Slingshots (1–19)**: Free (`$0`) → `$650` → `$2.4K` → `$8.5K` → `$30K` → `$110K` → `$420K` → `$1.6M` → `$6.5M` → `$26M` → `$110M` → `$480M` → `$2.2B` → `$11B` → `$55B` → `$280B` → `$1.5T` → `$8.5T` → `$50T`.
  - **Fertilizers (1–19)**: Free (`$0`) → `$450` → `$1.8K` → `$6.8K` → `$24K` → `$90K` → `$340K` → `$1.35M` → `$5.4M` → `$22M` → `$92M` → `$410M` → `$1.9B` → `$9.2B` → `$46B` → `$240B` → `$1.3T` → `$7.2T` → `$42T`.
  - **Plot Fence Upgrades (`FenceConfig`)**:
    | Level | Slots | Cost |
    |---|---|---|
    | 1 | 12 | Free |
    | 2 | 14 | `$5,000` |
    | 3 | 16 | `$75,000` |
    | 4 | 18 | `$1,500,000` |
    | 5 | 20 | `$35,000,000` |
  - **Trait Reroll (`RarityConfig`)**: `$500` per roll (`MythicPityMax = 100`, `SecretPityMax = 500`; `AutoRollIntervalSeconds = 0.55s`).

- **Plant Income & Sell Values** (`ExoticPlantsConfig` & `DataService`):
  - **Biome Base Income**: `8 * (3.35 ^ (BiomeIndex - 1))`.
  - **Tier Multipliers**: Tier 1 = `1.0x`, Tier 2 = `2.6x`, Tier 3 = `7.5x`.
  - **Base Cash/s**: `max(5, floor(baseIncome * tierMult + 0.5))`.
  - **Base Sell Value**: `max(25, BaseCashPerSec * 14)`.
  - **Placed Income/s**: `max(1, floor(BaseCashPerSec * MutationMult * SizeMult * (DoubleCashPass ? 2 : 1) * ServerCashBoost + 0.5))` (paid automatically every `1s` directly to `Cash` via `DataService.AddPassiveCash`; note `traitMult = 1` in `DataService`).
  - **Actual Sell Value**: `max(10, floor(BaseSellValue * MutationMult * SizeMult + 0.5))`.
  - **Offline Earnings**: `50%` of placed base × mutation × size rate (`GameConfig.OfflineEarningsRate = 0.5`, optionally doubled by `DoubleCash` when `GameConfig.OfflineDoubleCashApplies = true`, currently `false`), capped at `12 hours` (`MaxOfflineSeconds = 43200`), minimum `>10s` offline. Held in `PendingOfflineCash` until the player clicks **Claim** (`1x` via `Offline_Claim`) or **2X Claim** (`2x` via `OfflineDouble` DevProduct `3739612495`) in `OfflineEarningsGui`.

- **Seed Packs (`SeedPacksConfig`)**:
  - Seed plants cannot receive mutation or size multipliers (`Size = "Normal"`).
  - **Enchanted Seed** (`EnchantedSeed`, dynamic `BestPlantMult` off your best static plant): `Plant_13_2` Neon `1.25x` (35%), `Plant_13_3` Diamond `1.5x` (25%), `Plant_15_3` Gold `2x` (20%), `Plant_17_2` Crystal `2.5x` (12%), `Plant_18_3` Rainbow `3.5x` (6%), `Plant_19_3` Void `5x` (2%).
  - **Rainbow Seed** (`RainbowSeed`, locked base `CustomBaseCashPerSec` scaled off your best static plant at hatch time): `Plant_16_3` Rainbow `2x Base` (30%), `Plant_17_3` Rainbow `3x Base` (26%), `Plant_18_3` Rainbow `4x Base` (22%), `Plant_19_2` Diamond `5x Base` (14%), `Plant_19_3` Void `7.5x Base` (8%).

- **DevProduct Cash Rewards (`MonetizationConfig`)**:
  - `MoneyPack1`–`4`: `$1,000` / `$18,000` / `$350,000` / `$12,000,000`
  - `LuckyPack1`–`4`: `$2,500` / `$35,000` / `$750,000` / `$25,000,000`
