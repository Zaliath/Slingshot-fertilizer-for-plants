# Weather System

Dynamic server-wide weather events configured in `ReplicatedStorage.Config.WeatherConfig`, orchestrated by `ServerScriptService.Server.WeatherService`, rendered by `WeatherClient`, and surfaced on the bottom-right HUD tray by `BuffClient`.

## Automatic Cycle
- Between active weather events, servers rest in **Clear Skies** for a random `180–300s` (`3–5 min`).
- When an interval ends, `WeatherConfig.RollRandom` selects a weighted random weather event (avoiding immediate back-to-back repeats with `0.25x` repeat weight).
- Active weather buffs stack **multiplicatively** with GamePasses, Admin Abuse boosts, Traits, Friend Cash, and Roblox Premium.

## Weather Roster & Multipliers

| Key | Name | Weight | Default Duration | Growth Speed | Plant Luck | Mutation Luck | Cash Income | Badge |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `Clear` | Clear Skies | — | `3–5 min` gap | `1.0x` | `1.0x` | `1.0x` | `1.0x` | *(None)* |
| `Rain` | Rain | `40` | `2m 30s` (`150s`) | `1.5x` | `1.2x` | `1.25x` | `1.0x` | `RAIN` |
| `Sunburst` | Sunburst | `26` | `2m 30s` (`150s`) | `1.25x` | `1.0x` | `1.0x` | `1.5x` | `SUN` |
| `Thunderstorm` | Thunderstorm | `16` | `2m 00s` (`120s`) | `2.0x` | `1.35x` | `1.5x` | `1.0x` | `STORM` |
| `Starfall` | Starfall | `12` | `2m 00s` (`120s`) | `1.0x` | `1.75x` | `1.75x` | `1.25x` | `STARS` |
| `RainbowBreeze` | Rainbow Breeze | `6` | `1m 45s` (`105s`) | `1.5x` | `1.5x` | `2.0x` | `1.5x` | `PRISM` |

## Lighting & World Visuals
- `WeatherClient` snapshots baseline `Lighting`, `Atmosphere`, `ColorCorrection`, `SunRays`, and `Bloom` properties on boot (leaving `UIBackdropBlur` and `UIBackdropTint` untouched) and smoothly tweens over `3.5s`.
- Camera-anchored invisible `WeatherRig` emits falling rain streaks + floor splash droplets (`Rain`, `Thunderstorm`), warm golden sun motes (`Sunburst`), high-altitude shooting stars + dust (`Starfall`), and pastel confetti/pollen sparkles (`RainbowBreeze`).
- `Thunderstorm` additionally fires periodic (`8–15s`) lightning brightness flashes and pitched-down thunder SFX (`SuperSlam` / `ThrowImpact`).

## Admin Cmdr Control
- `weather <Clear|Rain|Sunburst|Thunderstorm|Starfall|RainbowBreeze> [duration] [local|global]` (alias `w`), max manual duration `3600s` (`1 hr`).
- `global` scope broadcasts across servers via `AdminEventService` (`MessagingService` + `MemoryStoreService`).
