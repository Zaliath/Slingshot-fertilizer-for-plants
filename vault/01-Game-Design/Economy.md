# Economy
- **Currencies**:
  - **Cash**: Primary soft currency (`leaderstats.Cash` stored as abbreviated `StringValue`, raw balance tracked in profile & `Cash` attribute), starting at `$0` (`GameConfig.StartingCash = 0`).
  - **Number Abbreviations (`NumberFormat`)**: Extended through `Tg` (`K`, `M`, `B`, `T`, `Qa`, `Qi`, `Sx`, `Sp`, `Oc`, `No`, `Dc`, `UDc`..`NoDc`, `Vg`..`NoVg`, `Tg`).
  - **Super Launches**: Consumable launch charges (`FreeSuperLaunches`, default `0`; purchased via `SuperLaunch` or `LuckyPack1`–`4` DevProducts, or granted by admin/events).

- **Power Levels, Practice Range & Launch XP (`LevelConfig`, `TrainingService`, `SlingshotService`)**:
  - **Throw Power**: `BaseThrowPower = 60` at `Lv. 1`, `+5` Power per level (`PowerPerLevel = 5`), up to `MaxLevel` (`3059`, covering all 21 biomes out to `15,360` studs).
  - **XP Curve**: `BaseXp = 22`, `XpPerArea = 4.0`, and monotonically increasing `PaceXp` + precomputed `LevelConfig.XpTable` (`XpTable[1] = 5`, `XpTable[lv] = max(raw, prev + 1)`) calibrated for ~16h (2 days) of optimal Robux-boosted play across 21 biomes.
  - **Slingshots (1–45)**: Sequential unlock (`$0` → `$1.2e69`), doubling `XpPerRep` each tier (`2^(Id - 1)`).
  - **Active Launch XP**: `(XpPerRep * 4) * TimingMult * (1 + HitRings * 0.5) * (UseSuper ? 2 : 1) * (1 + Trait.XpBonus) * (DoubleXPPass ? 2 : 1)` (`TimingMult`: `0.5x` WEAK → `1.75x` PERFECT!/SUPER!).
  - **Slingshot Practice Range**: Each plot spawns a `PracticePad` + bullseye target stand at `FenceConfig.PracticeRangeOffset` (`(-15.5, 0.51, -24.6)`), awarding `XpPerRep * (1 + Trait.XpBonus) * (DoubleXPPass ? 2 : 1)` every `0.5s` plus `+2x` clickable bullseye tap-bonuses.

- **Launch & RNG Formulas** (`SlingshotService` & `DataService`):
  - **Power Bar**: `SUPER!` = `1.50x` luck (`1.07x` dist); `|pos - 0.5| <= 0.04` -> `PERFECT!` (`1.50x` luck, `1.07x` dist); `<= 0.10` -> `GREAT!` (`1.25x` luck, `1.02x` dist); `<= 0.22` -> `GOOD` (`1.00x` luck, `0.96x` dist); `<= 0.36` -> `OKAY` (`0.75x` luck, `0.84x` dist); else `WEAK` (`0.50x` luck, `0.70x` dist).
  - **Launch Range (studs)**: `floor(LevelConfig.ThrowPowerForLevel(ThrowLevel) * distMult)`.
  - **Total Luck**: `Fertilizer.LuckMultiplier * (1 + Trait.LuckBonus) * ServerLuckBoost * WeatherLuckBoost * PremiumLuckBoost * powerMult * (isSuper ? 2.0 : 1.0)`.
  - **Plant Tier Weights**: Tier 1 = `68`, Tier 2 = `25 * (1 + (luck - 1) * 0.45)`, Tier 3 = `7 * (1 + (luck - 1) * 0.85)`.
  - **Mutations (`MutationsConfig`)**: Fixed `19.95%` base chance (`Gold 12%` 1.5x, `Crystal 4%` 2.5x, `Neon 2%` 4x, `Diamond 1.2%` 6x, `Rainbow 0.5%` 12x, `Void 0.25%` 20x), scaled mildly by Traits/Weather/Admin Abuse and hard-capped at `40%` (`55%` during Admin MutationLuck events). Fertilizers add `0%` flat mutation bonus.
  - **Size Weights**: `Small` 15, `Normal` 67, `Big` 14, `Giant` 4 (`Big`/`Giant` boosted `1.4x` when `Trait.XpBonus >= 0.4`).

- **Prices / Scaling**:
  - **Slingshots (1–45)**: Sequential unlocks, `$0` → `$1.2e69` (`1` → `2^44` XP/rep) across 21 biomes.
  - **Fertilizers (1–45)**: Sequential unlocks, `$0` → `$1e69` (`1.0x` → `35.0x` Luck, `0%` Mutation bonus).
  - **Plot Fence Upgrades (`FenceConfig`)**:
    | Level | Slots | Cost |
    |---|---|---|
    | 1 | 12 | Free |
    | 2 | 14 | `$25K` |
    | 3 | 16 | `$40M` |
    | 4 | 18 | `$50T` |
    | 5 | 20 | `$50Qi` |
  - **Trait Reroll (`RarityConfig`)**: Biome-scaled (`$100` at Biome 1 → `$5e64` at Biome 21 via `RarityConfig.GetRerollCost(highestBiome)`). Traits grant `XpBonus`, `LuckBonus`, and `MutationBonus` (`IncomeBonus = 0`).

- **Plant Income & Sell Values** (`ExoticPlantsConfig` & `DataService`):
  - **Biome Base Income**: Smooth kit-matched table across 21 biomes (Forest `$1`/`$5`/`$25`, Savanna `$40`/`$200`/`$1K`, Desert `$1.5K`/`$7.5K`/`$37.5K`, ..., Crystal Sky Citadel `$1.2e63` base).
  - **Tier Multipliers**: Tier 1 = `1.0x`, Tier 2 = `5.0x`, Tier 3 = `25.0x`.
  - **Base Cash/s**: `max(1, floor(baseIncome * tierMult + 0.5))`.
  - **Base Sell Value**: `max(5, BaseCashPerSec * 20)`.
  - **Placed Income/s**: `max(1, floor(BaseCashPerSec * MutationMult * SizeMult * (DoubleCashPass ? 2 : 1) * ServerCashBoost * (1 + FriendBonus) * (IsPremium ? 1.10 : 1.0) + 0.5))` paid automatically every `0.25s` (`0.25x` payout scale with remainder tracking).
  - **Actual Sell Value**: `max(10, floor(BaseSellValue * MutationMult * SizeMult + 0.5))`.
  - **Offline Earnings**: `50%` of placed base × mutation × size rate (`GameConfig.OfflineEarningsRate = 0.5`; `OfflineDoubleCashApplies = false`, `PremiumOfflineApplies = true`), capped at `12 hours` (`MaxOfflineSeconds = 43200`), minimum `>10s` offline. Held in `PendingOfflineCash` until the player clicks **Claim** (`1x` via `Offline_Claim`) or **2X Claim** (`2x` via `OfflineDouble` DevProduct `3739612495`) in `OfflineEarningsGui`.

- **Seed Packs (`SeedPacksConfig`)**:
  - Seed plants cannot receive mutation or size multipliers (`Size = "Normal"`).
  - **Enchanted Seed** (`EnchantedSeed`, dynamic `BestPlantMult` off your best static plant): `Plant_13_2` Neon `1.25x` (35%), `Plant_13_3` Diamond `1.5x` (25%), `Plant_15_3` Gold `2x` (20%), `Plant_17_2` Crystal `2.5x` (12%), `Plant_18_3` Rainbow `3.5x` (6%), `Plant_19_3` Void `5x` (2%).
  - **Rainbow Seed** (`RainbowSeed`, locked base `CustomBaseCashPerSec` scaled off your best static plant at hatch time): `Plant_16_3` Rainbow `2x Base` (30%), `Plant_17_3` Rainbow `3x Base` (26%), `Plant_18_3` Rainbow `4x Base` (22%), `Plant_19_2` Diamond `5x Base` (14%), `Plant_19_3` Void `7.5x Base` (8%).

- **Income-Scaled DevProduct Cash Rewards (`MonetizationConfig`)**:
  - Dynamically awards `max(MinAmount, floor(refIncomePerSec * Seconds + 0.5))` where `refIncomePerSec = max(liveIncomePerSec, BestIncomePerSec)`:
  - `MoneyPack1`–`4`: `180s` (`$250` min) / `900s` (`$2.5K` min) / `3600s` (`$25K` min) / `18000s` (`$250K` min)
  - `LuckyPack1`–`4`: Grants `3` / `10` / `35` / `60` Super Launches (`SuperLaunch` packs).
