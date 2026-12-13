# Roblox Studio Beta ParticleEmitter API & `VFXFactory`

Requires **File > Beta Features > ParticleEmitter Detail & Warp Effects** in Roblox Studio for live rendering of Detail, Warp, and Alpha Erosion properties. All scripts MUST assign these via `safeSet` (`pcall`) so places without the flag enabled never error.

---

## 1. Beta Property Reference (`ParticleEmitter` & `ParticleEmitter2D`)

### Alpha Erosion (Appearance)
| Property | Type | Default | Purpose |
| :--- | :--- | :--- | :--- |
| `AlphaErosion` | `NumberSequence` | `0` | Progressively dissolves the particle alpha channel over its lifetime (`0` = intact, `1` = eroded away). Ideal for organic flame tongues, soot, ink shards, and portals without flat opacity cuts. |

### Secondary Detail Texture (`Detail*`)
Blends a secondary pattern over the base texture while inheriting base `Size` and `Squash`.

| Property | Type | Default | Purpose |
| :--- | :--- | :--- | :--- |
| `DetailEnabled` | `boolean` | `false` | Enables the secondary texture layer (defaults to built-in cloud texture). |
| `DetailContent` | `Content` | built-in cloud | Secondary texture asset (`Content.fromUri("rbxassetid://...")`). |
| `DetailSize` | `NumberSequence` | `1` | UV scale of the detail texture over lifetime (higher = finer tiling). |
| `DetailSquash` | `NumberSequence` | `0` | Aspect ratio / squash of the detail layer over lifetime. |
| `DetailScrollSpeedX` | `NumberSequence` | `0` | Horizontal UV scroll speed across particle lifetime. |
| `DetailScrollSpeedY` | `NumberSequence` | `0` | Vertical UV scroll speed across particle lifetime. |
| `DetailRotation` | `NumberRange` | `0` | Initial rotation angle of the detail texture. |
| `DetailRotSpeed` | `NumberRange` | `0` | Angular rotation velocity of the detail texture. |
| `DetailWarpStrength` | `NumberSequence` | `1` | How strongly the Warp layer distorts the Detail texture's UVs. |

### Particle Warp (`Warp*`)
Uses a 2D vector field (Red & Green channels of `WarpContent`) to displace UVs. `BaseWarpStrength = 1` shifts UVs by `0.1` at full R/G channel intensity.

| Property | Type | Default | Purpose |
| :--- | :--- | :--- | :--- |
| `WarpEnabled` | `boolean` | `false` | Enables UV displacement (defaults to built-in simplex noise texture). |
| `WarpContent` | `Content` | built-in simplex | 2D displacement/noise texture (`Content.fromUri(...)`). |
| `BaseWarpStrength` | `NumberSequence` | `1` | Distortion intensity applied to the base texture over lifetime. |
| `WarpSize` | `NumberSequence` | `1` | Scale of the warp noise field over lifetime. |
| `WarpSquash` | `NumberSequence` | `0` | Aspect ratio of the warp field over lifetime. |
| `WarpScrollSpeedX` | `NumberSequence` | `0` | Horizontal UV scroll speed of the warp field. |
| `WarpScrollSpeedY` | `NumberSequence` | `0` | Vertical UV scroll speed of the warp field. |
| `WarpRotation` | `NumberRange` | `0` | Initial angle of the warp field. |
| `WarpRotSpeed` | `NumberRange` | `0` | Angular velocity of the warp field. |

---

## 2. Tested Beta Parameter Presets (from Showcases)

1. **Blackhole / Cellular Accretion Wings (`@firliciousfir`)**:
   - `LightEmission = 0.85`, `ZOffset = 0`, `LockedToPart = true`
   - `AlphaErosion = NumberSequence.new({ K(0, 0.12), K(0.5, 0.42), K(1, 0.92) })`
   - `DetailEnabled = true`, `DetailSize = NumberSequence.new(2.2)`, `DetailRotSpeed = NumberRange.new(-90, 90)`, `DetailWarpStrength = NumberSequence.new(1.4)`
   - `WarpEnabled = true`, `BaseWarpStrength = NumberSequence.new({ K(0, 0.6), K(1, 2.2) })`, `WarpScrollSpeedX = NumberSequence.new(0.8)`, `WarpRotSpeed = NumberRange.new(45, 90)`
2. **Organic Eroding Fire & Soot Plume (`@vinallac`)**:
   - Flame core: `LightEmission = 1`, `AlphaErosion = NumberSequence.new({ K(0, 0.05), K(0.65, 0.35), K(1, 0.95) })`, `WarpEnabled = true`, `BaseWarpStrength = NumberSequence.new({ K(0, 0.35), K(1, 1.45) })`, `WarpScrollSpeedY = NumberSequence.new(1.6)`, `DetailEnabled = true`, `DetailScrollSpeedY = NumberSequence.new(1.1)`.
   - Smoke backing: `LightEmission = 0`, `ZOffset = -1`, `AlphaErosion = NumberSequence.new({ K(0, 0.0), K(0.4, 0.25), K(1, 0.96) })`, `WarpEnabled = true`, `BaseWarpStrength = NumberSequence.new(0.85)`, `WarpScrollSpeedY = NumberSequence.new(0.5)`.
3. **High-Contrast Dark-Ink Energy Core (`@robloxwithai` / `@fadewhizz`)**:
   - Dark ink ring/smoke (`ZOffset = -1`, `LightEmission = 0`, dark `#0A0B10`), `AlphaErosion` ramping `0.1 -> 0.92`, `BaseWarpStrength = 1.6`.
   - Core burst (`ZOffset = 1`, `LightEmission = 1`), crisp radial/starburst texture, `Squash = NumberSequence.new(-2.2)` for `VelocityParallel` spikes.
4. **Celestial Swirling Mist (`@nortaxzz` / `@candyousee`)**:
   - `LightEmission = 0.7`, `DetailEnabled = true`, `DetailSize = NumberSequence.new(1.8)`, `DetailScrollSpeedX = NumberSequence.new(0.45)`, `WarpEnabled = true`, `BaseWarpStrength = NumberSequence.new(0.95)`, `AlphaErosion = NumberSequence.new({ K(0, 0.2), K(0.5, 0.45), K(1, 0.98) })`.

---

## 3. Ready-to-Use `VFXFactory.luau` (`ReplicatedStorage.VFX.VFXFactory`)

```lua
--!strict
-- ReplicatedStorage/VFX/VFXFactory.luau
local Debris = game:GetService("Debris")
local TweenService = game:GetService("TweenService")

local VFXFactory = {}

local warnedBetaMissing = false

function VFXFactory.safeSet(instance: Instance, propertyName: string, value: any): boolean
	local ok, err = pcall(function()
		(instance :: any)[propertyName] = value
	end)
	if not ok and not warnedBetaMissing then
		warnedBetaMissing = true
		warn(string.format(
			"[VFXFactory] Property '%s' unavailable (%s). Enable File > Beta Features > ParticleEmitter Detail & Warp Effects for full Beta visuals.",
			propertyName,
			tostring(err)
		))
	end
	return ok
end

function VFXFactory.toContent(assetIdOrUri: string): any
	if Content and Content.fromUri then
		return Content.fromUri(assetIdOrUri)
	end
	return assetIdOrUri
end

export type BetaEmitterConfig = {
	Name: string?,
	Texture: string?,
	Color: ColorSequence?,
	Size: NumberSequence?,
	Transparency: NumberSequence?,
	Squash: NumberSequence?,
	Lifetime: NumberRange?,
	Speed: NumberRange?,
	SpreadAngle: Vector2?,
	Acceleration: Vector3?,
	Drag: number?,
	Rate: number?,
	LightEmission: number?,
	LightInfluence: number?,
	ZOffset: number?,
	LockedToPart: boolean?,
	Orientation: Enum.ParticleOrientation?,
	Rotation: NumberRange?,
	RotSpeed: NumberRange?,
	EmissionDirection: Enum.NormalId?,
	-- Studio Beta properties
	AlphaErosion: NumberSequence?,
	DetailEnabled: boolean?,
	DetailTexture: string?,
	DetailSize: NumberSequence?,
	DetailSquash: NumberSequence?,
	DetailScrollSpeedX: NumberSequence?,
	DetailScrollSpeedY: NumberSequence?,
	DetailRotation: NumberRange?,
	DetailRotSpeed: NumberRange?,
	DetailWarpStrength: NumberSequence?,
	WarpEnabled: boolean?,
	WarpTexture: string?,
	BaseWarpStrength: NumberSequence?,
	WarpSize: NumberSequence?,
	WarpSquash: NumberSequence?,
	WarpScrollSpeedX: NumberSequence?,
	WarpScrollSpeedY: NumberSequence?,
	WarpRotation: NumberRange?,
	WarpRotSpeed: NumberRange?,
}

function VFXFactory.createBetaEmitter(parent: Instance, cfg: BetaEmitterConfig): ParticleEmitter
	local emitter = Instance.new("ParticleEmitter")
	emitter.Name = cfg.Name or "BetaEmitter"
	if cfg.Texture then
		emitter.Texture = cfg.Texture
	end
	if cfg.Color then emitter.Color = cfg.Color end
	if cfg.Size then emitter.Size = cfg.Size end
	if cfg.Transparency then emitter.Transparency = cfg.Transparency end
	if cfg.Squash then emitter.Squash = cfg.Squash end
	emitter.Lifetime = cfg.Lifetime or NumberRange.new(0.4, 0.75)
	emitter.Speed = cfg.Speed or NumberRange.new(0)
	emitter.SpreadAngle = cfg.SpreadAngle or Vector2.new(180, 180)
	emitter.Acceleration = cfg.Acceleration or Vector3.zero
	emitter.Drag = cfg.Drag or 0
	emitter.Rate = cfg.Rate or 0
	emitter.LightEmission = cfg.LightEmission ~= nil and cfg.LightEmission or 0.8
	emitter.LightInfluence = cfg.LightInfluence ~= nil and cfg.LightInfluence or 0
	emitter.ZOffset = cfg.ZOffset or 0
	emitter.LockedToPart = cfg.LockedToPart == true
	emitter.Orientation = cfg.Orientation or Enum.ParticleOrientation.FacingCamera
	emitter.Rotation = cfg.Rotation or NumberRange.new(0, 360)
	emitter.RotSpeed = cfg.RotSpeed or NumberRange.new(0)
	emitter.EmissionDirection = cfg.EmissionDirection or Enum.NormalId.Top

	-- Studio Beta: Alpha Erosion, Secondary Detail Texture, Particle Warp
	if cfg.AlphaErosion then
		VFXFactory.safeSet(emitter, "AlphaErosion", cfg.AlphaErosion)
	end
	if cfg.DetailEnabled ~= nil then
		VFXFactory.safeSet(emitter, "DetailEnabled", cfg.DetailEnabled)
	end
	if cfg.DetailTexture then
		VFXFactory.safeSet(emitter, "DetailContent", VFXFactory.toContent(cfg.DetailTexture))
	end
	if cfg.DetailSize then VFXFactory.safeSet(emitter, "DetailSize", cfg.DetailSize) end
	if cfg.DetailSquash then VFXFactory.safeSet(emitter, "DetailSquash", cfg.DetailSquash) end
	if cfg.DetailScrollSpeedX then VFXFactory.safeSet(emitter, "DetailScrollSpeedX", cfg.DetailScrollSpeedX) end
	if cfg.DetailScrollSpeedY then VFXFactory.safeSet(emitter, "DetailScrollSpeedY", cfg.DetailScrollSpeedY) end
	if cfg.DetailRotation then VFXFactory.safeSet(emitter, "DetailRotation", cfg.DetailRotation) end
	if cfg.DetailRotSpeed then VFXFactory.safeSet(emitter, "DetailRotSpeed", cfg.DetailRotSpeed) end
	if cfg.DetailWarpStrength then VFXFactory.safeSet(emitter, "DetailWarpStrength", cfg.DetailWarpStrength) end

	if cfg.WarpEnabled ~= nil then
		VFXFactory.safeSet(emitter, "WarpEnabled", cfg.WarpEnabled)
	end
	if cfg.WarpTexture then
		VFXFactory.safeSet(emitter, "WarpContent", VFXFactory.toContent(cfg.WarpTexture))
	end
	if cfg.BaseWarpStrength then VFXFactory.safeSet(emitter, "BaseWarpStrength", cfg.BaseWarpStrength) end
	if cfg.WarpSize then VFXFactory.safeSet(emitter, "WarpSize", cfg.WarpSize) end
	if cfg.WarpSquash then VFXFactory.safeSet(emitter, "WarpSquash", cfg.WarpSquash) end
	if cfg.WarpScrollSpeedX then VFXFactory.safeSet(emitter, "WarpScrollSpeedX", cfg.WarpScrollSpeedX) end
	if cfg.WarpScrollSpeedY then VFXFactory.safeSet(emitter, "WarpScrollSpeedY", cfg.WarpScrollSpeedY) end
	if cfg.WarpRotation then VFXFactory.safeSet(emitter, "WarpRotation", cfg.WarpRotation) end
	if cfg.WarpRotSpeed then VFXFactory.safeSet(emitter, "WarpRotSpeed", cfg.WarpRotSpeed) end

	emitter.Parent = parent
	return emitter
end

function VFXFactory.createAnchor(cf: CFrame, lifetime: number?): Part
	local part = Instance.new("Part")
	part.Name = "VFXAnchor"
	part.Size = Vector3.new(0.2, 0.2, 0.2)
	part.CFrame = cf
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.Massless = true
	part.CastShadow = false
	part.Transparency = 1
	part.Parent = workspace
	if lifetime and lifetime > 0 then
		Debris:AddItem(part, lifetime)
	end
	return part
end

function VFXFactory.createRibbonBeam(
	parent: Instance,
	p0: Vector3,
	p1: Vector3,
	color: ColorSequence,
	width0: number,
	width1: number,
	curveSize0: number?,
	curveSize1: number?,
	texture: string?
): (Beam, Attachment, Attachment)
	local a0 = Instance.new("Attachment")
	a0.Position = p0
	a0.Parent = parent

	local a1 = Instance.new("Attachment")
	a1.Position = p1
	a1.Parent = parent

	local beam = Instance.new("Beam")
	beam.Attachment0 = a0
	beam.Attachment1 = a1
	beam.Color = color
	beam.Width0 = width0
	beam.Width1 = width1
	beam.CurveSize0 = curveSize0 or 0
	beam.CurveSize1 = curveSize1 or 0
	beam.FaceCamera = true
	beam.LightEmission = 1
	beam.LightInfluence = 0
	beam.Segments = 16
	beam.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0),
		NumberSequenceKeypoint.new(0.85, 0.2),
		NumberSequenceKeypoint.new(1, 1),
	})
	if texture then
		beam.Texture = texture
		beam.TextureMode = Enum.TextureMode.Stretch
		beam.TextureSpeed = 2.5
	end
	beam.Parent = parent
	return beam, a0, a1
end

function VFXFactory.createShockwaveSphere(
	cf: CFrame,
	color: Color3,
	startSize: Vector3,
	endSize: Vector3,
	duration: number,
	material: Enum.Material?,
	startTransparency: number?
): Part
	local sphere = Instance.new("Part")
	sphere.Name = "VFXShockwave"
	sphere.Shape = Enum.PartType.Ball
	sphere.Size = startSize
	sphere.CFrame = cf
	sphere.Material = material or Enum.Material.Neon
	sphere.Color = color
	sphere.Transparency = startTransparency or 0.15
	sphere.Anchored = true
	sphere.CanCollide = false
	sphere.CanQuery = false
	sphere.CanTouch = false
	sphere.CastShadow = false
	sphere.Parent = workspace

	local tween = TweenService:Create(
		sphere,
		TweenInfo.new(duration, Enum.EasingStyle.Exponential, Enum.EasingDirection.Out),
		{
			Size = endSize,
			Transparency = 1,
		}
	)
	tween:Play()
	Debris:AddItem(sphere, duration + 0.05)
	return sphere
end

function VFXFactory.spawnClientDebris(
	origin: Vector3,
	count: number,
	radius: number,
	minSpeed: number,
	maxSpeed: number,
	color: Color3?,
	material: Enum.Material?
)
	local rng = Random.new()
	for i = 1, count do
		local angle = (i / count) * math.pi * 2 + rng:NextNumber(-0.25, 0.25)
		local dist = rng:NextNumber(1.2, radius)
		local chunk = Instance.new("Part")
		chunk.Name = "VFXDebris"
		chunk.Size = Vector3.new(
			rng:NextNumber(0.6, 1.7),
			rng:NextNumber(0.4, 1.1),
			rng:NextNumber(0.6, 1.7)
		)
		chunk.CFrame = CFrame.new(origin + Vector3.new(math.cos(angle) * dist, 0.6, math.sin(angle) * dist))
			* CFrame.Angles(rng:NextNumber(0, 6), rng:NextNumber(0, 6), rng:NextNumber(0, 6))
		chunk.Color = color or Color3.fromRGB(36, 36, 42)
		chunk.Material = material or Enum.Material.Slate
		chunk.CanCollide = true
		chunk.CanQuery = false
		chunk.CanTouch = false
		chunk.CollisionGroup = "Default"
		chunk.Parent = workspace

		local outward = Vector3.new(math.cos(angle), rng:NextNumber(0.75, 1.65), math.sin(angle)).Unit
		chunk.AssemblyLinearVelocity = outward * rng:NextNumber(minSpeed, maxSpeed)
		chunk.AssemblyAngularVelocity = Vector3.new(
			rng:NextNumber(-14, 14),
			rng:NextNumber(-14, 14),
			rng:NextNumber(-14, 14)
		)

		task.delay(1.1, function()
			if chunk.Parent then
				chunk.CanCollide = false
				TweenService:Create(chunk, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.In), {
					Transparency = 1,
					Size = Vector3.zero,
				}):Play()
				Debris:AddItem(chunk, 0.5)
			end
		end)
	end
end

function VFXFactory.flashPointLight(parent: Instance, color: Color3, brightness: number, range: number, duration: number)
	local light = Instance.new("PointLight")
	light.Color = color
	light.Brightness = brightness
	light.Range = range
	light.Shadows = false
	light.Parent = parent

	TweenService:Create(light, TweenInfo.new(duration, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Brightness = 0,
		Range = range * 1.35,
	}):Play()
	Debris:AddItem(light, duration + 0.05)
end

return VFXFactory
