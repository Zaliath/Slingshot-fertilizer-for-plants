---
name: roblox-vfx-juice
description: >-
  Build fast-paced, high-dopamine Roblox VFX and client-side "game feel" juice
  for viral Roblox slop, RNG, simulator, and battlegrounds games. Always uses
  Roblox Studio Beta ParticleEmitter features (AlphaErosion, Detail secondary
  textures, Particle Warp) and always bundles procedural camera shake
  (Camera.CFrame spring recoil and Humanoid.CameraOffset), FOV punch tweens,
  and optional anime impact frames into modular Luau scripts.
---

# Roblox VFX & Juice (`roblox-vfx-juice`)

Generate modular, client-rendered, high-dopamine Roblox VFX that pair layered
Studio Beta particle emitters, beams, rings, and lighting flashes with mandatory
client camera shake and FOV punch.

## Core Pacing Formula (5-Beat Dopamine Curve)

Derived from 15 viral Roblox VFX showcases (`@firliciousfir`, `@nortaxzz`,
`@the.forgotten.uni`, `@robloxwithai`, `@candyousee`, `@vinallac`, `@fadewhizz`,
`@brookz34`, `@uksd._`, `@sevens.v`, `@vurkkdev`):

1. **Anticipation / Wind-Up (`0.15s–0.45s` slop, up to `1.0s` rare/ult)**:
   Inward converging streaks, rotating ground sigil/ring, darken skybox slightly
   for ultimates, and tighten FOV (`70 -> 62–64`).
2. **Singularity Compression (`0.05s–0.12s`, `@uksd._` pattern)**:
   Collapse swirling energy inward into a bright vertical/pinpoint flare right
   before detonation so the burst scale feels 2–3x larger.
3. **Peak Impact + Hitstop + Optional Impact Frame (`0.03s–0.08s`)**:
   - Stack a **dark negative-space backing** (`LightEmission = 0`, black ink/smoke
     at `ZOffset = -1`) behind an **additive white-hot core** (`LightEmission = 1`,
     `ZOffset = +1`)—or invert it with a **pitch-black star core** (`ZOffset = +2`)
     over a glowing white/neon rim (`@vurkkdev` / `@firliciousfir`).
   - Layer 3–4 curved `Beam`/`Trail` ribbons, concentric shockwave rings with
     optional RGB chromatic edge tint (`@nortaxzz`), a short ground `PointLight`
     flash, and an optional 1–2 frame B&W/inverted anime impact flash.
   - **Always fire `VFXJuice` on this beat** (camera shake + FOV snap + hitstop).
4. **Secondary Expansion & Debris (`0.15s–0.45s`)**:
   Translucent expanding shockwave dome, parallel glowing ground-gouge beams for
   dashes (`@fadewhizz`), and client-only flying blocky debris chunks.
5. **Organic Dissipation (`0.40s–1.80s`)**:
   Dissolve smoke/energy via `AlphaErosion` + `WarpEnabled` + `DetailEnabled`
   instead of flat uniform transparency fade, with high-`Drag` drifting embers.

## Mandatory Studio Beta Particle Features

Always configure new `ParticleEmitter` instances with Roblox Studio Beta
**ParticleEmitter Detail & Warp Effects** properties (see
[beta-particle-api.md](./references/beta-particle-api.md) for exact property
types, defaults, and 4 tested presets):

- **`AlphaErosion`** (`NumberSequence`): `0` at spawn -> `0.55–0.95` over
  lifetime so flames, dark ink, and smoke tear apart organically.
- **`DetailEnabled` / `DetailContent` / `DetailScrollSpeedX|Y` / `DetailSize` / `DetailRotSpeed` / `DetailWarpStrength`**:
  Blend crisp secondary noise, starlight, or flame tongues over a soft base.
- **`WarpEnabled` / `WarpContent` / `BaseWarpStrength` / `WarpSize` / `WarpScrollSpeedX|Y`**:
  Use the 2D vector field (R/G channels) to distort base and detail UVs into
  swirling blackhole wings, heat haze, or liquid plasma.
- **Beta-Safe Wrapper**: Always assign Beta properties through `safeSet(inst, prop, val)`
  using `pcall` so code runs cleanly even if a developer hasn't toggled
  `File > Beta Features > ParticleEmitter Detail & Warp Effects` yet (log one
  clear reminder warning once per session if unavailable).

### Emitter Rules That Prevent Flat VFX

- **`Squash` Sign Rule**: **Negative `Squash` (`< 0`, e.g. `-2.2`)** with
  `Enum.ParticleOrientation.VelocityParallel` stretches particles along velocity
  into razor-sharp sparks and starburst streaks; **positive `Squash` (`> 0`)**
  flattens horizontally into ground rings/wisps.
- **Burst Discipline**: Set `Rate = 0` and trigger `:Emit(count)` on burst
  emitters; reserve `Rate > 0` strictly for continuous wind-up or RNG aura loops.

## Mandatory Bundled Client-Side Game Feel ("Juice")

Never ship dry emitters without `VFXJuice`. Every effect module's `.Play()`
must bundle client-side juice via [juice-camera-module.md](./references/juice-camera-module.md):

1. **Procedural Screen Shake** (support both channels + distance attenuation):
   - **`Camera.CFrame` spring/Perlin recoil**: Directional punch + damped
     `math.noise` + Dutch-angle roll (`RenderStepped` bound at
     `Enum.RenderPriority.Camera.Value + 1`, auto-unbound when settled).
   - **`Humanoid.CameraOffset` channel**: Safe mode for default Roblox camera
     scripts and rapid simulator/slop clicking without fighting camera rotation.
2. **FOV Punch Tweens (`TweenService` on `Camera.FieldOfView`)**:
   - Cache true `baseFov` cleanly so rapid spam never drifts FOV.
   - Tighten `-5` to `-10` on wind-up -> 1-frame `Exponential Out` snap `+10` to
     `+22` on impact -> `Quad Out` / `Back Out` settle back to `baseFov`.
3. **Anime Impact Frames & Micro-Hitstop**:
   - Token-guarded `ColorCorrectionEffect` + `BloomEffect` flashes (`BW`,
     `InvertedBW`, `DoubleBW`, `Crimson`, `Void`) for `0.03s–0.08s` (`1–2`
     frames per polarity), guaranteed to clean up even on rapid re-triggers.

## Modular Luau Architecture

Structure generated VFX cleanly under `ReplicatedStorage.VFX`:

1. `ReplicatedStorage.VFX.VFXJuice` — Camera shake (`CFrame` + `CameraOffset`),
   FOV punch, impact frames, `MicroHitstop` (see [juice-camera-module.md](./references/juice-camera-module.md)).
2. `ReplicatedStorage.VFX.VFXFactory` — `safeSet`, `createBetaEmitter`,
   `createRibbonBeam`, `createShockwaveRing`, `spawnClientDebris`,
   `flashPointLight` (see [beta-particle-api.md](./references/beta-particle-api.md)).
3. `ReplicatedStorage.VFX.Effects.<EffectName>` — Self-contained effect module:
   - `.Play(originCFrame: CFrame, options: { Intensity: number?, Color: Color3?, CameraMode: ("CFrame" | "HumanoidOffset" | "Both")?, ImpactFrame: string? }?)`
   - `.BindToTrack(track: AnimationTrack, originGetter: () -> CFrame)` connecting
     `"WindUp"`, `"Snap"`, and `"Impact"` `KeyframeMarker`s directly to R6
     animations from `roblox-r6-animations`.
4. **Optional Studio Command Bar Preview**: When asked for a quick test or
   showcase, include a concise Command Bar runner or reference the harness in
   [vfx-recipes-and-timings.md](./references/vfx-recipes-and-timings.md).

## Workflow & Verification Checklist

1. Read [reference-study.md](./references/reference-study.md) if choosing a
   visual style/palette or pacing curve from the 15 analyzed showcases.
2. Ensure `VFXFactory` and `VFXJuice` exist (or output them alongside the new
   effect module).
3. Author `Effects.<EffectName>` with all 5 beats, Beta emitter settings
   (`AlphaErosion` + `Detail*` + `Warp*`), negative-space backing (`LightEmission = 0`),
   client-only parts (`Anchored = true`, `CanCollide = false`, `CanQuery = false`,
   `CanTouch = false`, `CastShadow = false`), and `Debris:AddItem` cleanup.
4. Verify:
   - Server never spawns particles or tweens VFX—server fires a lightweight
     `RemoteEvent` and every nearby client plays `Effects.<EffectName>.Play(...)`.
   - Rapidly calling `.Play()` 5x in 0.5s does not drift `Camera.FieldOfView` or
     leave `ColorCorrectionEffect` stuck enabled.
   - All temporary parts/attachments clean up automatically within `<= 3s` (or
     `.Destroy()` handle returned for looping RNG auras).
