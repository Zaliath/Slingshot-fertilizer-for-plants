# Game Idea
- **Pitch**: Aim and launch fertilizer from your slingshot across 19 escalating biomes to discover rare, mutated, and giant exotic plants, plant them on your plot to generate passive Cash, and upgrade your gear to reach the Eclipse Kingdom.
- **Core loop**:
  1. Walk to `Workspace.StarterArea` and time the slingshot power bar (`WEAK` 0.50x to `PERFECT!` 1.50x, or `SUPER!` 2.00x with a Super Launch).
  2. Fertilizer flies downrange based on equipped [[Slingshots/_Index|Slingshot]] reach, power multiplier, and active [[Traits/_Index|Trait]] `RangeBonus`, landing in one of 19 [[Zones/_Index|Zones]].
  3. Roll an exotic [[Plants/_Index|Plant]] (Tier 1–3, weighted by player Luck), a [[Sizes/_Index|Size]] (`Small` to `Giant`), and an optional [[Mutations/_Index|Mutation]] (`Gold` to `Void`). Rare catches trigger a reveal cutscene.
  4. Caught plants go into your Backpack (max 80) as Tools: place them on your plot (`12`–`20` slots) or manage them via the right-side **Plants** menu (`PlantsGui`, with **Equip Best** and **Unequip All**) to automatically earn passive Cash/s directly into your balance (no manual collection), defend against periodic Critter Raids (`45s`), or sell duplicates at `Workspace.SellPlace`.
  5. Walk between your assigned plot (where you spawn), `Workspace.StarterArea`, your plot's Fertilizer/Slingshot shop pads, `Workspace.TraitRerollPlace`, and `Workspace.SellPlace` to reinvest Cash into stronger [[Slingshots/_Index|Slingshots]], luckier [[Fertilizers/_Index|Fertilizers]], Plot Fence upgrades, and player Trait rerolls. Returning players are greeted with an Offline Earnings modal (`OfflineEarningsGui`) to claim `1x` Cash or `2X` via Robux.
  6. Compete on 3 global `OrderedDataStore` leaderboards (`TotalMoney`, `LuckiestCatch`, `BestIncome`) in `Workspace.Leaderboards`.
- **Progression**:
  - **19 Biomes**: [[Forest]] (`Z -8..-259`) through [[Eclipse Kingdom]] (`Z -9736..-11474`).
  - **19 Slingshots**: [[Twig Slingshot]] (200 studs, Free) to [[Eclipse Nova]] (11,410 studs, `$50T`).
  - **19 Fertilizers**: [[Garden Compost]] (1.0x luck, Free) to [[Eclipse Stardust]] (48.0x luck, +52% mutation bonus, `$42T`).
  - **57 Exotic Plants**: 3 tiers per biome, tracked in `IndexGui` (`DiscoveredPlants`).
  - **5 Plot Fence Levels**: 12 → 14 → 16 → 18 → 20 plant slots (`FenceConfig`).
  - **Player Traits**: 16 traits across 5 tiers (`Common`–`Secret`), with Mythic pity (100) and Secret pity (500).
- **Target audience**: Roblox tycoon / RNG-collector / incremental progression players.
- **Monetization**:
  - **3 GamePasses**: `DoubleCash` (2x Cash), `DoubleLuck` (2x Plant Luck), `AutoTraitRoll` (Auto-roll traits with Stop-On protection, 99 R$).
  - **18 DevProducts**: `EnchantedSeed` packs (1/3/10), `RainbowSeed` packs (1/3), `SuperLaunch`, `LuckyPack` 1–4 (Cash), `MoneyPack` 1–4 (Cash), `OfflineDouble`, and 3 Gift GamePasses (`GiftDoubleCash`, `GiftDoubleLuck`, `GiftAutoTraitRoll`).
