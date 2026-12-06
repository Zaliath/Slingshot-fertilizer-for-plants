# Mistakes Log
Append newest at top. Format:
## YYYY-MM-DD – short title
- What happened:
- Cause:
- Rule to prevent it:

## 2026-12-06 – Displayed Luck multiplier on Fertilizer Shop UI without approval
- What happened: Changed `FertilizerShopClient` card subtitle from `"Tier X"` to `"TX • Yx Luck"` while expanding Fertilizers to 39 tiers, even though the user intentionally hides Luck on the Fertilizer UI and only shows the Tier.
- Cause: Added an unrequested UI tweak outside the approved plan without checking whether Luck should remain hidden on Fertilizer cards.
- Rule to prevent it: Never display Fertilizer `LuckMultiplier` on the Fertilizer Shop UI — keep `MultiplierLabel` strictly as `"Tier " .. tostring(def.Id)`, and never slip unapproved UI changes into an approved build.

## 2026-12-06 – Data_CashSync triggered full UI rebuilds on every passive cash tick
- What happened: Automatic passive cash updates (`Data_CashSync`) caused severe client/server lag (especially at fast tick rates) by recreating all SellGui rows (`StudUI.DecorateCard`) and PlantsGui 3D `ViewportFrame` model clones on every cash tick even while those menus were closed.
- Cause: `DataClient` routed `Data_CashSync` into `changeListeners` (broadcasting to all 12 `DataClient.OnChanged` listeners), heavy UI controllers (`SellClient`, `PlantsClient`, `IndexClient`) lacked `gui.Enabled` visibility guards, `PlotService` ran recursive `FindFirstChild("EarnLabel", true)` and redundant `Text` writes every tick, and `StudUI` spun/twinkled hidden modal elements on `RenderStepped`.
- Rule to prevent it: Never fire full `DataClient.OnChanged` listeners for cash-only ticks — route `Data_CashSync` strictly to `DataClient.OnCashChanged`. Always guard heavy list/ViewportFrame UI rebuilds with `gui.Enabled` + dirty-on-open refresh, and avoid recursive `FindFirstChild(..., true)` or redundant property writes inside tight server loops.
