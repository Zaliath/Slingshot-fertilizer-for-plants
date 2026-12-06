# Economy
- **Currencies**:
  - **Cash**: Primary soft currency (`leaderstats.Cash` stored as abbreviated `StringValue`, raw balance tracked in profile & `Cash` attribute), starting at `$250` (`GameConfig.StartingCash`).
  - **Number Abbreviations (`NumberFormat`)**: Extended through `Vg` and beyond: `K`, `M`, `B`, `T`, `Qa`, `Qi`, `Sx`, `Sp`, `Oc`, `No`, `Dc`, `UDc`, `DDc`, `TDc`, `QaDc`, `QiDc`, `SxDc`, `SpDc`, `OcDc`, `NoDc`, `Vg`, `UVg`, `DVg`, `TVg`, `QaVg`, `QiVg`.
  - **Super Launches**: Consumable launch charges (`FreeSuperLaunches`, default `0`; purchased via `SuperLaunch` DevProduct or granted by admin/events).

- **Launch & RNG Formulas** (`SlingshotService` & `DataService`):
  - **Power Bar**: `SUPER!` = `2.0x` luck (`1.18x` dist); `|pos - 0.5| <= 0.04` -> `PERFECT!` (`1.50x` luck, `1.07x` dist); `<= 0.10` -> `GREAT!` (`1.25x` luck, `1.02x` dist); `<= 0.22` -> `GOOD` (`1.00x` luck, `0.96x` dist); `<= 0.36` -> `OKAY` (`0.75x` luck, `0.84x` dist); else `WEAK` (`0.50x` luck, `0.70x` dist). Sweet spot threshold in `GameConfig`: `0.84`.
  - **Launch Range (studs)**: `floor(Slingshot.Reach * (1 + Trait.RangeBonus))`. Land distance: `clamp(reach * distMult, 40, 11420)`. Each Slingshot tier guarantees reaching its target zone on a `GOOD` throw.
  - **Total Luck**: `Fertilizer.LuckMultiplier * (1 + Trait.LuckBonus) * (DoubleLuckPass ? 2 : 1) * ServerLuckBoost * PremiumLuckBoost * powerMult * (isSuper ? 2.5 : 1.0)`.
  - **Plant Tier Weights**: Tier 1 = `68`, Tier 2 = `25 * (1 + (luck - 1) * 0.45)`, Tier 3 = `7 * (1 + (luck - 1) * 0.85)`.
  - **Mutation Trigger Chance**: `clamp(0.14 + Fertilizer.MutationBonus + Trait.MutationBonus + (isSuper ? 0.30 : 0), 0, 0.90)`.
  - **Size Weights**: `Small` 15, `Normal` 67, `Big` 14, `Giant` 4 (`Big`/`Giant` boosted `1.8x` when `Trait.RangeBonus >= 0.4`).

- **Prices / Scaling**:
  - **Slingshots (1–39)**: Free (`$0`) → `$34UVg` across 19 biomes (1/zone for Biomes 1–5, 2/zone for Biomes 6–13, 3/zone for Biomes 14–19; see [[02-Content/Slingshots/_Index|Slingshots]]).
  - **Fertilizers (1–39)**: Free (`$0`) → `$27UVg` with `1.0x` → `240.0x` Luck and `+0%` → `+66%` Mutation bonus (see [[02-Content/Fertilizers/_Index|Fertilizers]]).
  - **Plot Fence Upgrades (`FenceConfig`)**:
    | Level | Slots | Cost |
    |---|---|---|
    | 1 | 12 | Free |
    | 2 | 14 | `$50K` |
    | 3 | 16 | `$2.5B` |
    | 4 | 18 | `$500Qi` |
    | 5 | 20 | `$50Dc` |
  - **Trait Reroll (`RarityConfig`)**: `$500` per roll (`MythicPityMax = 100`, `SecretPityMax = 500`; `AutoRollIntervalSeconds = 0.55s`).

- **Plant Income & Sell Values** (`ExoticPlantsConfig` & `DataService`):
  - **Biome Base Income**: `8 * (2800 ^ (BiomeIndex - 1))` (Biome 1 starts at `$8/s`–`$60/s`, Biome 19 reaches `$895.23NoDc/s`–`$6.71Vg/s` base).
  - **Tier Multipliers**: Tier 1 = `1.0x`, Tier 2 = `2.6x`, Tier 3 = `7.5x`.
  - **Base Cash/s**: `max(5, floor(baseIncome * tierMult + 0.5))`.
  - **Base Sell Value**: `max(25, BaseCashPerSec * 14)`.
  - **Placed Income/s**: `max(1, floor(BaseCashPerSec * MutationMult * SizeMult * (DoubleCashPass ? 2 : 1) * ServerCashBoost * (1 + FriendBonus) * (IsPremium ? 1.10 : 1.0) + 0.5))` paid automatically every `0.25s` (`0.25x` payout scale with remainder tracking).
  - **Actual Sell Value**: `max(10, floor(BaseSellValue * MutationMult * SizeMult + 0.5))`.
  - **Offline Earnings**: `50%` of placed base × mutation × size rate (`GameConfig.OfflineEarningsRate = 0.5`; `OfflineDoubleCashApplies = false`, `PremiumOfflineApplies = true`), capped at `12 hours` (`MaxOfflineSeconds = 43200`), minimum `>10s` offline. Held in `PendingOfflineCash` until the player clicks **Claim** (`1x` via `Offline_Claim`) or **2X Claim** (`2x` via `OfflineDouble` DevProduct `3739612495`) in `OfflineEarningsGui`.

- **Seed Packs (`SeedPacksConfig`)**:
  - Seed plants cannot receive mutation or size multipliers (`Size = "Normal"`).
  - **Enchanted Seed** (`EnchantedSeed`, dynamic `BestPlantMult` off your best static plant): `Plant_13_2` Neon `1.25x` (35%), `Plant_13_3` Diamond `1.5x` (25%), `Plant_15_3` Gold `2x` (20%), `Plant_17_2` Crystal `2.5x` (12%), `Plant_18_3` Rainbow `3.5x` (6%), `Plant_19_3` Void `5x` (2%).
  - **Rainbow Seed** (`RainbowSeed`, locked base `CustomBaseCashPerSec` scaled off your best static plant at hatch time): `Plant_16_3` Rainbow `2x Base` (30%), `Plant_17_3` Rainbow `3x Base` (26%), `Plant_18_3` Rainbow `4x Base` (22%), `Plant_19_2` Diamond `5x Base` (14%), `Plant_19_3` Void `7.5x Base` (8%).

- **Income-Scaled DevProduct Cash Rewards (`MonetizationConfig`)**:
  - Dynamically awards `max(MinAmount, floor(refIncomePerSec * Seconds + 0.5))` where `refIncomePerSec = max(liveIncomePerSec, BestIncomePerSec)`:
  - `MoneyPack1`–`4`: `180s` (`$5K` min) / `900s` (`$150K` min) / `3600s` (`$5M` min) / `18000s` (`$250M` min)
  - `LuckyPack1`–`4`: `300s` (`$12K` min) / `1500s` (`$350K` min) / `6000s` (`$15M` min) / `28800s` (`$750M` min)
