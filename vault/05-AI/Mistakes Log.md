# Mistakes Log
Append newest at top. Format:
## YYYY-MM-DD – short title
- What happened:
- Cause:
- Rule to prevent it:

## 2026-12-06 – Data_CashSync triggered full UI rebuilds on every passive cash tick
- What happened: Automatic passive cash updates (`Data_CashSync`) caused severe client/server lag (especially at fast tick rates) by recreating all SellGui rows (`StudUI.DecorateCard`) and PlantsGui 3D `ViewportFrame` model clones on every cash tick even while those menus were closed.
- Cause: `DataClient` routed `Data_CashSync` into `changeListeners` (broadcasting to all 12 `DataClient.OnChanged` listeners), heavy UI controllers (`SellClient`, `PlantsClient`, `IndexClient`) lacked `gui.Enabled` visibility guards, `PlotService` ran recursive `FindFirstChild("EarnLabel", true)` and redundant `Text` writes every tick, and `StudUI` spun/twinkled hidden modal elements on `RenderStepped`.
- Rule to prevent it: Never fire full `DataClient.OnChanged` listeners for cash-only ticks — route `Data_CashSync` strictly to `DataClient.OnCashChanged`. Always guard heavy list/ViewportFrame UI rebuilds with `gui.Enabled` + dirty-on-open refresh, and avoid recursive `FindFirstChild(..., true)` or redundant property writes inside tight server loops.
