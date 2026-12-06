# Gotchas
Known traps in this project/Roblox. Add as discovered.
- Server vs client: never trust client for currency/damage; validate on server.
- Anchored/CanCollide defaults when generating parts.
- Use DataStore pcall + retry.
- **Studio Place Title Mismatch**: The Roblox Studio place is titled `"Throw seeds for animals!"` (`placeId: 82842620795855`), while the repository and actual game content are `Slingshot-fertilizer-for-plants`.
- **Biome #2 Key Spelling**: `Workspace.Biomes.Savana` and `BiomesConfig.Biomes[2].Key` are spelled `Savana` (one `n`), whereas `BiomesConfig.Biomes[2].Name` (display name) is `Savanna`. Always use `Key` for Workspace lookups.
- **Plant Name Spacing**: `Plant_18_2` (`Cursed Carnival` Tier 2) is spelled `CarouselSnapper` (no space) in `ExoticPlantsConfig`.
- **Legacy Shop/UI Naming**: `StarterGui.FoodShop`, `StarterGui.SlingshotShop.Templates.FoodCard`, and `FenceConfig.FoodShopOffset` use `Food` naming for the Fertilizer Shop / shop card template.
- **MutationTextures vs MutationsConfig**: `ReplicatedStorage.MutationTextures` contains `Emerald` and `Ruby` textures, whereas `MutationsConfig` currently defines `Gold`, `Crystal`, `Neon`, `Diamond`, `Rainbow`, and `Void` (applied via `PlantVisuals` color/material/particles).
- **Traits are Player-Level (not Per-Plant)**: `TraitService` rolls `profile.ActiveTrait` (`DataService.reconcileProfile` explicitly resets `rec.Trait = ""` on all backpack and placed plants). Also, `RarityConfig.Traits` defines `IncomeBonus`, but `DataService.ComputePlantIncomePerSec` currently hardcodes `local traitMult = 1`—only `LuckBonus`, `RangeBonus`, and `MutationBonus` are applied in gameplay.
- **Friend Boost & Roblox Premium Benefits**: `DataService` stacks `+10%` Cash per friend in the server (`FriendCashBonusCap = 0.50`, effectively `+40%` max in 5-plot servers) and Roblox Premium (`+10%` Cash, `+25%` Luck, `PremiumOfflineApplies = true`) multiplicatively with GamePasses and Server Boosts.
- **Group Reward Verification**: `GroupRewardService` (`Workspace.GroupRewardPlace` + `StarterGui.GroupRewardGui`) resolves `game.CreatorId` automatically when the place is group-owned (or `GameConfig.GroupId` if `> 0`) and uses `GroupService:GetGroupsAsync` for live non-cached membership checks so players don't need to rejoin. Roblox provides no API to verify game Likes/Upvotes, so Step 1 ("Like the Game") is UI-only while Step 2 (Group Membership) is strictly enforced server-side.
- **Fertilizer UI Shows Tier Only**: Never display Fertilizer `LuckMultiplier` on `StarterGui.FoodShop` (`FertilizerShopClient`); keep `MultiplierLabel` strictly as `"Tier " .. tostring(def.Id)`.
