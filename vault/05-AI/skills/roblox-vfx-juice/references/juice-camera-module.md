# Client Game Feel ("Juice") & `VFXJuice.luau`

Every impact or climax trigger in a high-dopamine Roblox game MUST fire `VFXJuice` on the client.

## Key Design Guarantees

1. **Dual Shake Channels**:
   - `"CFrame"`: Damped spring + `math.noise` recoil + Dutch-angle Z-roll (`RenderStepped` at `Enum.RenderPriority.Camera.Value + 1`, auto-unbound once settled so idle cost is zero).
   - `"HumanoidOffset"`: Modifies `Humanoid.CameraOffset` cleanly without fighting custom/default Roblox `CameraScript` rotation (ideal for rapid clickers, slingshot throws, and simulator harvesting).
   - `"Both"`: Blends both for maximum impact weight.
2. **Drift-Free FOV Punch**:
   - Tracks `baseFov` explicitly (updated only when no FOV punch is active) so rapid-fire triggers never permanently lock the camera at `95` or `58` FOV.
3. **Token-Safe Anime Impact Frames**:
   - Uses a single pooled `ColorCorrectionEffect` + `BloomEffect` under `Lighting` guarded by an incrementing `impactToken` so overlapping explosions always restore clean lighting.

---

## Ready-to-Use `VFXJuice.luau` (`ReplicatedStorage.VFX.VFXJuice`)

```lua
--!strict
-- ReplicatedStorage/VFX/VFXJuice.luau
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local VFXJuice = {}

local RENDER_BIND_NAME = "VFXJuice_CameraShake"

local shakeBound = false
local shakeTime = 0
local posAmplitude = Vector3.zero
local posVelocity = Vector3.zero
local rotAmplitude = Vector3.zero -- (pitch, yaw, dutchRoll) in degrees
local rotVelocity = Vector3.zero
local offsetAmplitude = Vector3.zero
local lastAppliedCFrame = CFrame.identity
local lastAppliedHumOffset = Vector3.zero

local fovToken = 0
local baseFov: number? = nil
local activeFovTween: Tween? = nil

local impactToken = 0
local impactCC: ColorCorrectionEffect? = nil
local impactBloom: BloomEffect? = nil

local function getHumanoid(): Humanoid?
	local player = Players.LocalPlayer
	local char = player and player.Character
	return char and char:FindFirstChildOfClass("Humanoid") or nil
end

local function ensureLightingEffects(): (ColorCorrectionEffect, BloomEffect)
	if not impactCC or not impactCC.Parent then
		local existing = Lighting:FindFirstChild("VFXJuice_ImpactCC")
		if existing and existing:IsA("ColorCorrectionEffect") then
			impactCC = existing
		else
			local cc = Instance.new("ColorCorrectionEffect")
			cc.Name = "VFXJuice_ImpactCC"
			cc.Enabled = false
			cc.Parent = Lighting
			impactCC = cc
		end
	end
	if not impactBloom or not impactBloom.Parent then
		local existing = Lighting:FindFirstChild("VFXJuice_ImpactBloom")
		if existing and existing:IsA("BloomEffect") then
			impactBloom = existing
		else
			local bloom = Instance.new("BloomEffect")
			bloom.Name = "VFXJuice_ImpactBloom"
			bloom.Enabled = false
			bloom.Parent = Lighting
			impactBloom = bloom
		end
	end
	return impactCC :: ColorCorrectionEffect, impactBloom :: BloomEffect
end

local function stepShake(dt: number)
	local cam = workspace.CurrentCamera
	if not cam then
		return
	end

	-- Remove previous frame's additive delta if camera hasn't been teleported
	local hum = getHumanoid()
	if hum and lastAppliedHumOffset.Magnitude > 0 then
		hum.CameraOffset -= lastAppliedHumOffset
	end
	lastAppliedHumOffset = Vector3.zero

	shakeTime += dt

	-- Critically-damped spring decay for directional kick + Perlin tremor
	local decay = math.exp(-13 * dt)
	posAmplitude = (posAmplitude + posVelocity * dt) * decay
	posVelocity *= math.exp(-16 * dt)
	rotAmplitude = (rotAmplitude + rotVelocity * dt) * decay
	rotVelocity *= math.exp(-16 * dt)
	offsetAmplitude *= math.exp(-14 * dt)

	local settleThreshold = 0.004
	if posAmplitude.Magnitude < settleThreshold
		and rotAmplitude.Magnitude < 0.02
		and offsetAmplitude.Magnitude < settleThreshold
	then
		posAmplitude = Vector3.zero
		posVelocity = Vector3.zero
		rotAmplitude = Vector3.zero
		rotVelocity = Vector3.zero
		offsetAmplitude = Vector3.zero
		lastAppliedCFrame = CFrame.identity
		shakeBound = false
		RunService:UnbindFromRenderStep(RENDER_BIND_NAME)
		return
	end

	local n1 = math.noise(shakeTime * 38, 1.7, 0.3)
	local n2 = math.noise(shakeTime * 38, 9.2, 4.1)
	local n3 = math.noise(shakeTime * 32, 3.5, 8.8)

	local cframeDelta = CFrame.new(
		posAmplitude.X * n1,
		posAmplitude.Y * n2,
		posAmplitude.Z
	) * CFrame.Angles(
		math.rad(rotAmplitude.X * n2),
		math.rad(rotAmplitude.Y * n1),
		math.rad(rotAmplitude.Z * (0.65 + 0.35 * n3))
	)

	cam.CFrame = cam.CFrame * cframeDelta
	lastAppliedCFrame = cframeDelta

	if hum and offsetAmplitude.Magnitude > 0.001 then
		local humDelta = Vector3.new(
			offsetAmplitude.X * n1,
			offsetAmplitude.Y * n2,
			offsetAmplitude.Z * n3
		)
		hum.CameraOffset += humDelta
		lastAppliedHumOffset = humDelta
	end
end

local function ensureShakeBound()
	if shakeBound then
		return
	end
	shakeBound = true
	RunService:BindToRenderStep(
		RENDER_BIND_NAME,
		Enum.RenderPriority.Camera.Value + 1,
		stepShake
	)
end

local function distanceScale(originPos: Vector3?, maxRange: number?): number
	if not originPos then
		return 1
	end
	local cam = workspace.CurrentCamera
	if not cam then
		return 1
	end
	local range = maxRange or 90
	local dist = (cam.CFrame.Position - originPos).Magnitude
	return math.clamp(1 - (dist / range), 0, 1)
end

export type ShakeOptions = {
	Mode: ("CFrame" | "HumanoidOffset" | "Both")?,
	PosStrength: number?,
	RotStrength: number?,
	RollAngle: number?, -- Dutch-angle roll kick in degrees (e.g. 6..16)
	Origin: Vector3?,
	MaxRange: number?,
	RecoilDirection: Vector3?, -- Optional world pushback direction
}

function VFXJuice.Shake(opts: ShakeOptions)
	local scale = distanceScale(opts.Origin, opts.MaxRange)
	if scale <= 0.02 then
		return
	end

	local mode = opts.Mode or "Both"
	local posStr = (opts.PosStrength or 0.7) * scale
	local rotStr = (opts.RotStrength or 2.5) * scale
	local roll = (opts.RollAngle or 0) * scale

	if mode == "CFrame" or mode == "Both" then
		posAmplitude += Vector3.new(posStr, posStr, 0)
		rotAmplitude += Vector3.new(rotStr, rotStr, roll)
		if opts.RecoilDirection and opts.RecoilDirection.Magnitude > 0.001 then
			local cam = workspace.CurrentCamera
			if cam then
				local localDir = cam.CFrame:VectorToObjectSpace(opts.RecoilDirection.Unit)
				posVelocity += localDir * (posStr * 18)
			end
		end
	end

	if mode == "HumanoidOffset" or mode == "Both" then
		offsetAmplitude += Vector3.new(posStr * 0.85, posStr * 0.85, posStr * 0.4)
	end

	ensureShakeBound()
end

function VFXJuice.FOVPunch(
	windUpDelta: number,
	windUpTime: number,
	snapDelta: number,
	snapTime: number,
	recoverTime: number
)
	local cam = workspace.CurrentCamera
	if not cam then
		return
	end

	fovToken += 1
	local myToken = fovToken
	if activeFovTween then
		activeFovTween:Cancel()
	end
	if baseFov == nil then
		baseFov = cam.FieldOfView
	end
	local targetBase = baseFov :: number

	local function runSnap()
		if myToken ~= fovToken then return end
		local snapTween = TweenService:Create(
			cam,
			TweenInfo.new(math.max(0.02, snapTime), Enum.EasingStyle.Exponential, Enum.EasingDirection.Out),
			{ FieldOfView = math.clamp(targetBase + snapDelta, 35, 115) }
		)
		activeFovTween = snapTween
		snapTween:Play()
		snapTween.Completed:Once(function()
			if myToken ~= fovToken then return end
			local recoverTween = TweenService:Create(
				cam,
				TweenInfo.new(math.max(0.05, recoverTime), Enum.EasingStyle.Back, Enum.EasingDirection.Out),
				{ FieldOfView = targetBase }
			)
			activeFovTween = recoverTween
			recoverTween:Play()
			recoverTween.Completed:Once(function()
				if myToken == fovToken then
					baseFov = nil
					activeFovTween = nil
				end
			end)
		end)
	end

	if windUpTime > 0 and math.abs(windUpDelta) > 0.01 then
		local windTween = TweenService:Create(
			cam,
			TweenInfo.new(windUpTime, Enum.EasingStyle.Quad, Enum.EasingDirection.InOut),
			{ FieldOfView = math.clamp(targetBase + windUpDelta, 35, 115) }
		)
		activeFovTween = windTween
		windTween:Play()
		windTween.Completed:Once(runSnap)
	else
		runSnap()
	end
end

export type ImpactStyle = "BW" | "InvertedBW" | "DoubleBW" | "Crimson" | "Void"

function VFXJuice.ImpactFrame(style: ImpactStyle, duration: number?)
	local cc, bloom = ensureLightingEffects()
	impactToken += 1
	local myToken = impactToken
	local dur = duration or 0.055

	local function applyPreset(s: string)
		cc.Enabled = true
		bloom.Enabled = true
		if s == "BW" then
			cc.Saturation = -1
			cc.Contrast = 2.4
			cc.Brightness = 0.25
			cc.TintColor = Color3.new(1, 1, 1)
			bloom.Intensity = 1.8
			bloom.Threshold = 0.75
		elseif s == "InvertedBW" then
			cc.Saturation = -1
			cc.Contrast = -2.2
			cc.Brightness = 0.08
			cc.TintColor = Color3.new(1, 1, 1)
			bloom.Intensity = 1.4
			bloom.Threshold = 0.8
		elseif s == "Crimson" then
			cc.Saturation = -0.3
			cc.Contrast = 1.8
			cc.Brightness = -0.1
			cc.TintColor = Color3.fromRGB(255, 75, 90)
			bloom.Intensity = 2.0
			bloom.Threshold = 0.7
		elseif s == "Void" then
			cc.Saturation = 0.25
			cc.Contrast = 1.4
			cc.Brightness = -0.22
			cc.TintColor = Color3.fromRGB(165, 120, 255)
			bloom.Intensity = 2.2
			bloom.Threshold = 0.65
		end
	end

	task.spawn(function()
		if style == "DoubleBW" then
			applyPreset("BW")
			task.wait(dur * 0.5)
			if myToken ~= impactToken then return end
			applyPreset("InvertedBW")
			task.wait(dur * 0.5)
		else
			applyPreset(style)
			task.wait(dur)
		end

		if myToken == impactToken then
			cc.Enabled = false
			bloom.Enabled = false
		end
	end)
end

function VFXJuice.MicroHitstop(track: AnimationTrack?, holdSeconds: number)
	if not track or not track.IsPlaying then
		return
	end
	local prevSpeed = track.Speed
	track:AdjustSpeed(0.03)
	task.delay(holdSeconds, function()
		if track.IsPlaying then
			track:AdjustSpeed(prevSpeed > 0 and prevSpeed or 1)
		end
	end)
end

export type JuicePreset = "LightClick" | "HeavySlam" | "DashLaunch" | "RarePull" | "UltimateCutscene"

function VFXJuice.PlayPreset(preset: JuicePreset, origin: Vector3?)
	if preset == "LightClick" then
		VFXJuice.Shake({ Mode = "HumanoidOffset", PosStrength = 0.35, Origin = origin })
		VFXJuice.FOVPunch(0, 0, 5, 0.04, 0.14)
	elseif preset == "HeavySlam" then
		VFXJuice.Shake({ Mode = "Both", PosStrength = 1.25, RotStrength = 4.5, RollAngle = 7, Origin = origin })
		VFXJuice.FOVPunch(-6, 0.12, 14, 0.04, 0.28)
		VFXJuice.ImpactFrame("DoubleBW", 0.07)
	elseif preset == "DashLaunch" then
		VFXJuice.Shake({ Mode = "Both", PosStrength = 0.95, RotStrength = 3.2, RollAngle = 14, Origin = origin })
		VFXJuice.FOVPunch(-8, 0.08, 18, 0.05, 0.25)
	elseif preset == "RarePull" then
		VFXJuice.Shake({ Mode = "Both", PosStrength = 1.1, RotStrength = 3.8, RollAngle = 5, Origin = origin })
		VFXJuice.FOVPunch(-10, 0.30, 16, 0.06, 0.42)
		VFXJuice.ImpactFrame("Void", 0.07)
	elseif preset == "UltimateCutscene" then
		VFXJuice.Shake({ Mode = "Both", PosStrength = 1.65, RotStrength = 6.0, RollAngle = 11, Origin = origin })
		VFXJuice.FOVPunch(-11, 0.28, 22, 0.05, 0.48)
		VFXJuice.ImpactFrame("DoubleBW", 0.08)
	end
end

return VFXJuice
