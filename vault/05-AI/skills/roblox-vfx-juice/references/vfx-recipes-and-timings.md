# Viral VFX Archetypes & Ready-to-Run Luau Recipes

Use these recipes inside `ReplicatedStorage.VFX.Effects.<EffectName>` or paste into the Roblox Studio Command Bar for instant visual previewing. Every recipe assumes `VFXFactory` and `VFXJuice` are installed in `ReplicatedStorage.VFX`.

---

## Recipe 1: Heavy Slam + Crater + 2-Frame B&W Impact (`@the.forgotten.uni` / `@nortaxzz`)

```lua
--!strict
-- ReplicatedStorage/VFX/Effects/HeavySlamVFX.luau
local Debris = game:GetService("Debris")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local VFX = ReplicatedStorage:WaitForChild("VFX")
local VFXFactory = require(VFX:WaitForChild("VFXFactory"))
local VFXJuice = require(VFX:WaitForChild("VFXJuice"))

local HeavySlamVFX = {}

local DEFAULT_SPARK = "rbxassetid://243098098"
local DEFAULT_SMOKE = "rbxassetid://1084991215"
local DEFAULT_RING = "rbxassetid://1084962479"

function HeavySlamVFX.Play(originCF: CFrame, options: { Color: Color3?, CameraMode: ("CFrame" | "HumanoidOffset" | "Both")?, Intensity: number? }?)
	local opts = options or {}
	local accent = opts.Color or Color3.fromRGB(0, 200, 255)
	local intensity = opts.Intensity or 1

	local anchor = VFXFactory.createAnchor(originCF, 2.2)

	-- 1. Negative-space dark smoke ring backing (LightEmission = 0, ZOffset = -1)
	local darkSmoke = VFXFactory.createBetaEmitter(anchor, {
		Name = "DarkInkSmoke",
		Texture = DEFAULT_SMOKE,
		Color = ColorSequence.new(Color3.fromRGB(16, 18, 24)),
		Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 2.5 * intensity),
			NumberSequenceKeypoint.new(0.4, 7.5 * intensity),
			NumberSequenceKeypoint.new(1, 10.5 * intensity),
		}),
		Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.15),
			NumberSequenceKeypoint.new(1, 1),
		}),
		Lifetime = NumberRange.new(0.55, 0.95),
		Speed = NumberRange.new(12, 26),
		SpreadAngle = Vector2.new(85, 85),
		Drag = 4.5,
		LightEmission = 0,
		ZOffset = -1,
		AlphaErosion = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0),
			NumberSequenceKeypoint.new(0.45, 0.3),
			NumberSequenceKeypoint.new(1, 0.96),
		}),
		WarpEnabled = true,
		BaseWarpStrength = NumberSequence.new(1.1),
		WarpScrollSpeedY = NumberSequence.new(0.75),
		DetailEnabled = true,
		DetailSize = NumberSequence.new(1.6),
	})

	-- 2. Eroding blue flame plume (Beta Detail + Warp + AlphaErosion)
	local flamePlume = VFXFactory.createBetaEmitter(anchor, {
		Name = "ErodingPlume",
		Texture = DEFAULT_SMOKE,
		Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0, Color3.new(1, 1, 1)),
			ColorSequenceKeypoint.new(0.25, accent),
			ColorSequenceKeypoint.new(1, Color3.fromRGB(25, 45, 160)),
		}),
		Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 2.0 * intensity),
			NumberSequenceKeypoint.new(0.35, 6.2 * intensity),
			NumberSequenceKeypoint.new(1, 2.4 * intensity),
		}),
		Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.05),
			NumberSequenceKeypoint.new(0.85, 0.45),
			NumberSequenceKeypoint.new(1, 1),
		}),
		Lifetime = NumberRange.new(0.45, 0.75),
		Speed = NumberRange.new(16, 34),
		SpreadAngle = Vector2.new(32, 32),
		Drag = 3.2,
		LightEmission = 0.95,
		ZOffset = 1,
		AlphaErosion = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.08),
			NumberSequenceKeypoint.new(0.55, 0.42),
			NumberSequenceKeypoint.new(1, 0.95),
		}),
		DetailEnabled = true,
		DetailSize = NumberSequence.new(2.0),
		DetailScrollSpeedY = NumberSequence.new(1.4),
		DetailWarpStrength = NumberSequence.new(1.3),
		WarpEnabled = true,
		BaseWarpStrength = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.45),
			NumberSequenceKeypoint.new(1, 1.85),
		}),
		WarpScrollSpeedY = NumberSequence.new(1.8),
	})

	-- 3. Negative-Squash velocity streaks (Squash < 0 stretches along velocity!)
	local streaks = VFXFactory.createBetaEmitter(anchor, {
		Name = "ImpactStreaks",
		Texture = DEFAULT_SPARK,
		Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0, Color3.new(1, 1, 1)),
			ColorSequenceKeypoint.new(1, accent),
		}),
		Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 1.3 * intensity),
			NumberSequenceKeypoint.new(1, 0),
		}),
		Squash = NumberSequence.new(-2.4),
		Orientation = Enum.ParticleOrientation.VelocityParallel,
		Lifetime = NumberRange.new(0.22, 0.42),
		Speed = NumberRange.new(45, 85),
		SpreadAngle = Vector2.new(75, 75),
		Acceleration = Vector3.new(0, -65, 0),
		Drag = 2.0,
		LightEmission = 1,
		ZOffset = 2,
	})

	-- 4. Flat ground shockwave ring (Squash > 0 or Perpendicular)
	local ring = VFXFactory.createBetaEmitter(anchor, {
		Name = "GroundRing",
		Texture = DEFAULT_RING,
		Color = ColorSequence.new(Color3.new(1, 1, 1), accent),
		Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 1.5),
			NumberSequenceKeypoint.new(1, 16 * intensity),
		}),
		Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0),
			NumberSequenceKeypoint.new(1, 1),
		}),
		Orientation = Enum.ParticleOrientation.VelocityPerpendicular,
		EmissionDirection = Enum.NormalId.Top,
		Lifetime = NumberRange.new(0.32, 0.36),
		Speed = NumberRange.new(0.01),
		LightEmission = 1,
		ZOffset = 1,
	})

	-- Fire emitters + lighting + debris + mandatory camera juice
	darkSmoke:Emit(18)
	flamePlume:Emit(22)
	streaks:Emit(28)
	ring:Emit(1)

	VFXFactory.createShockwaveSphere(
		originCF,
		accent,
		Vector3.one * 2,
		Vector3.one * (18 * intensity),
		0.28,
		Enum.Material.ForceField,
		0.2
	)
	VFXFactory.flashPointLight(anchor, accent, 8 * intensity, 28, 0.35)
	VFXFactory.spawnClientDebris(originCF.Position, 10, 4.5, 22, 48)

	VFXJuice.Shake({
		Mode = opts.CameraMode or "Both",
		PosStrength = 1.2 * intensity,
		RotStrength = 4.2 * intensity,
		RollAngle = 7 * intensity,
		Origin = originCF.Position,
	})
	VFXJuice.FOVPunch(-6, 0.10, 15, 0.04, 0.28)
	VFXJuice.ImpactFrame("DoubleBW", 0.065)

	return anchor
end

function HeavySlamVFX.BindToTrack(track: AnimationTrack, originGetter: () -> CFrame)
	local conn1 = track:GetMarkerReachedSignal("WindUp"):Connect(function()
		VFXJuice.FOVPunch(-7, 0.16, 0, 0.01, 0.05)
	end)
	local conn2 = track:GetMarkerReachedSignal("Impact"):Connect(function()
		VFXJuice.MicroHitstop(track, 0.055)
		HeavySlamVFX.Play(originGetter())
	end)
	track.Ended:Once(function()
		conn1:Disconnect()
		conn2:Disconnect()
	end)
end

return HeavySlamVFX
```

---

## Recipe 2: Singularity Compression -> Eclipse Burst (`@uksd._` / `@candyousee`)

1. **Wind-Up (`0.0s–0.35s`)**: Spawn a shrinking sphere (`Size 14 -> 0.3` over `0.35s`, `Quad In`) + inward suction particles (`Speed = -24`, `LockedToPart = true`) + `FOVPunch(-9, 0.35, ...)`.
2. **Singularity Hold (`0.35s–0.43s`)**: Brief `0.08s` crisp vertical cyan/white pinpoint flare (`Squash = -3.0`, `Size = 8`).
3. **Detonation (`0.43s`)**: Fire `VFXJuice.PlayPreset("UltimateCutscene", origin)`, spawn a dark **black-hole core sphere** (`Color3.new(0,0,0)`, `Material.Neon` or `SmoothPlastic`, `Size = 6`) inside a glowing white/indigo `ForceField` shell (`Size 2 -> 28`), plus `AlphaErosion` + `WarpEnabled` radial accretion ribbons.

---

## Recipe 3: Dash Haymaker + Parallel Ground Gouge Beams (`@fadewhizz`)

1. Spawn 4 parallel `VFXFactory.createRibbonBeam` strips along the dash vector `originCF.LookVector * -24` to `originCF.Position`, spaced `±1.2` and `±2.4` studs laterally along `RightVector`, then tween `Width0/Width1` to `0` over `0.55s`.
2. Trigger `VFXJuice.Shake({ Mode = "CFrame", PosStrength = 1.0, RotStrength = 3.5, RollAngle = 16, RecoilDirection = -originCF.LookVector })` for the signature Dutch-angle punch camera.

---

## Recipe 4: Sol's RNG / Rare Pull Looping Celestial Aura (`@candyousee` / `@nortaxzz`)

1. Attach a root `Model` or `Attachment` to the player's `HumanoidRootPart` (with `Anchored = false`, `Massless = true`, `WeldConstraint` to `HumanoidRootPart`).
2. Layer:
   - Rotating ground arcane `SurfaceGui`/`Decal` disc (`RunService.Heartbeat` spin `35 deg/s`)
   - Continuous `Rate = 18` swirling mist emitter (`WarpEnabled = true`, `DetailEnabled = true`, `AlphaErosion` `0.15 -> 0.95`)
   - Figure-8 (`∞`) or orbital twin `Beam` ribbons using oscillating `Attachment` CFrames
   - On initial pull equip, fire `VFXJuice.PlayPreset("RarePull", hrp.Position)` once for instant dopamine.

---

## Recipe 5: Studio Command Bar Live Preview Harness

Paste into the Roblox Studio Command Bar (while `Run` or `Edit` mode, or `Play` for Camera FOV/Shake) to test `HeavySlamVFX` at your camera focus:

```lua
local RS = game:GetService("ReplicatedStorage")
local effect = require(RS.VFX.Effects.HeavySlamVFX)
local cam = workspace.CurrentCamera
local targetPos = cam.CFrame.Position + cam.CFrame.LookVector * 22
local ray = workspace:Raycast(targetPos + Vector3.new(0, 15, 0), Vector3.new(0, -40, 0))
local hitCF = CFrame.new(ray and ray.Position or targetPos)
effect.Play(hitCF)
```
