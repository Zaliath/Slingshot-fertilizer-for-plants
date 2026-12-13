# Ready-to-Run Roblox Studio Command Bar Builder (`BuildR6Animation`)

Paste scripts generated from this template directly into the **Roblox Studio Command Bar** (`View > Command Bar`).
- If an R6 rig (`Model` with `Humanoid` + `Torso`) is selected in **Explorer**, the script saves into `<SelectedRig>.AnimSaves`.
- Otherwise, it saves into `ServerStorage.AnimSaves`.
- Supports `Ctrl/Cmd+Z` undo via `ChangeHistoryService`.

```lua
--!strict
-- Roblox Studio Command Bar Script: Builds an R6 KeyframeSequence
local ChangeHistoryService = game:GetService("ChangeHistoryService")
local Selection = game:GetService("Selection")
local ServerStorage = game:GetService("ServerStorage")

local ANIMATION_NAME = "HeavySlam_Slop"
local PRIORITY = Enum.AnimationPriority.Action
local LOOP = false
local SAVE_MODE: "Auto" | "SelectedRig" | "ServerStorage" = "Auto"

local JOINT_ROT: { [string]: CFrame } = {
	Torso = CFrame.Angles(math.rad(-90), 0, math.rad(180)),
	Head = CFrame.Angles(math.rad(-90), 0, math.rad(180)),
	["Right Arm"] = CFrame.Angles(0, math.rad(90), 0),
	["Left Arm"] = CFrame.Angles(0, math.rad(-90), 0),
	["Right Leg"] = CFrame.Angles(0, math.rad(90), 0),
	["Left Leg"] = CFrame.Angles(0, math.rad(-90), 0),
}

local function pose(x: number, y: number, z: number, rx: number, ry: number, rz: number): CFrame
	return CFrame.new(x, y, z) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))
end

local function toJointSpace(partName: string, charDelta: CFrame): CFrame
	local r = JOINT_ROT[partName]
	if not r then
		return charDelta
	end
	return r:Inverse() * charDelta * r
end

type PoseSpec = {
	CFrame: CFrame?,
	EasingStyle: Enum.PoseEasingStyle?,
	EasingDirection: Enum.PoseEasingDirection?,
}

type KeyframeSpec = {
	Time: number,
	Name: string?,
	Markers: { { Name: string, Value: string? } }?,
	Poses: { [string]: PoseSpec },
}

local function makePose(name: string, weight: number, spec: PoseSpec?): Pose
	local p = Instance.new("Pose")
	p.Name = name
	p.Weight = weight
	if spec and spec.CFrame then
		p.CFrame = toJointSpace(name, spec.CFrame)
	else
		p.CFrame = CFrame.identity
	end
	if spec and spec.EasingStyle then
		p.EasingStyle = spec.EasingStyle
	end
	if spec and spec.EasingDirection then
		p.EasingDirection = spec.EasingDirection
	end
	return p
end

local LIMB_NAMES = { "Head", "Right Arm", "Left Arm", "Right Leg", "Left Leg" }

local function buildKeyframe(spec: KeyframeSpec): Keyframe
	local kf = Instance.new("Keyframe")
	kf.Name = spec.Name or string.format("KF_%.2f", spec.Time)
	kf.Time = spec.Time

	local hrp = makePose("HumanoidRootPart", 0, nil)
	hrp.Parent = kf

	local torso = makePose("Torso", 1, spec.Poses.Torso)
	torso.Parent = hrp

	for _, limbName in ipairs(LIMB_NAMES) do
		local limbPose = makePose(limbName, 1, spec.Poses[limbName])
		limbPose.Parent = torso
	end

	if spec.Markers then
		for _, m in ipairs(spec.Markers) do
			local marker = Instance.new("KeyframeMarker")
			marker.Name = m.Name
			marker.Value = m.Value or ""
			marker.Parent = kf
		end
	end

	return kf
end

local function resolveSaveFolder(): Instance
	if SAVE_MODE == "SelectedRig" or SAVE_MODE == "Auto" then
		for _, item in ipairs(Selection:Get()) do
			if item:IsA("Model") and item:FindFirstChild("Torso") and item:FindFirstChildOfClass("Humanoid") then
				local saves = item:FindFirstChild("AnimSaves")
				if not saves then
					local folder = Instance.new("Model")
					folder.Name = "AnimSaves"
					folder.Parent = item
					return folder
				end
				return saves
			end
		end
		if SAVE_MODE == "SelectedRig" then
			warn("[BuildR6Animation] SAVE_MODE='SelectedRig' but no R6 rig was selected; falling back to ServerStorage.AnimSaves.")
		end
	end

	local ssSaves = ServerStorage:FindFirstChild("AnimSaves")
	if not ssSaves then
		ssSaves = Instance.new("Folder")
		ssSaves.Name = "AnimSaves"
		ssSaves.Parent = ServerStorage
	end
	return ssSaves
end

-- Define Keyframes (Example: Heavy Ban-Hammer Overhead Slam)
local KEYFRAMES: { KeyframeSpec } = {
	{
		Time = 0.00,
		Name = "Start",
		Poses = {
			Torso = { CFrame = CFrame.identity, EasingStyle = Enum.PoseEasingStyle.Cubic, EasingDirection = Enum.PoseEasingDirection.InOut },
			Head = { CFrame = CFrame.identity },
			["Right Arm"] = { CFrame = CFrame.identity },
			["Left Arm"] = { CFrame = CFrame.identity },
			["Right Leg"] = { CFrame = CFrame.identity },
			["Left Leg"] = { CFrame = CFrame.identity },
		},
	},
	{
		Time = 0.18,
		Name = "Anticipation",
		Markers = { { Name = "WindUp" } },
		Poses = {
			Torso = { CFrame = pose(0, -0.55, 0.15, 18, 0, 0), EasingStyle = Enum.PoseEasingStyle.Cubic, EasingDirection = Enum.PoseEasingDirection.Out },
			Head = { CFrame = pose(0, 0, 0, -14, 0, 0) },
			["Right Arm"] = { CFrame = pose(0, 0.15, 0, 155, 0, 12) },
			["Left Arm"] = { CFrame = pose(0, 0.15, 0, 155, 0, -12) },
			["Right Leg"] = { CFrame = pose(0.15, 0.45, -0.30, 42, -8, 12) },
			["Left Leg"] = { CFrame = pose(-0.15, 0.45, 0.25, -32, 8, -12) },
		},
	},
	{
		Time = 0.28,
		Name = "ApexTuck",
		Poses = {
			Torso = { CFrame = pose(0, 2.15, -0.20, 26, 0, 0), EasingStyle = Enum.PoseEasingStyle.Linear },
			Head = { CFrame = pose(0, 0, 0, -18, 0, 0) },
			["Right Arm"] = { CFrame = pose(0, 0.20, 0, 168, 0, 8) },
			["Left Arm"] = { CFrame = pose(0, 0.20, 0, 168, 0, -8) },
			["Right Leg"] = { CFrame = pose(0, 0.50, -0.45, 54, 0, 10) },
			["Left Leg"] = { CFrame = pose(0, 0.50, -0.45, 54, 0, -10) },
		},
	},
	{
		Time = 0.33, -- 3-frame snap impact!
		Name = "SlamImpact",
		Markers = { { Name = "Snap" }, { Name = "Impact" } },
		Poses = {
			Torso = { CFrame = pose(0, -0.82, -0.62, -42, 0, 0), EasingStyle = Enum.PoseEasingStyle.Linear },
			Head = { CFrame = pose(0, 0, 0, 32, 0, 0) },
			["Right Arm"] = { CFrame = pose(0, 0, -0.20, 72, 0, 8) },
			["Left Arm"] = { CFrame = pose(0, 0, -0.20, 72, 0, -8) },
			["Right Leg"] = { CFrame = pose(0.15, 0.62, -0.48, 52, -10, 12) },
			["Left Leg"] = { CFrame = pose(-0.15, 0.28, 0.62, -58, 10, -12) },
		},
	},
	{
		Time = 0.40,
		Name = "HitstopRecoil",
		Poses = {
			Torso = { CFrame = pose(0, -0.78, -0.60, -39, 0, 0), EasingStyle = Enum.PoseEasingStyle.Cubic, EasingDirection = Enum.PoseEasingDirection.Out },
			Head = { CFrame = pose(0, 0, 0, 28, 0, 0) },
			["Right Arm"] = { CFrame = pose(0, 0, -0.20, 75, 0, 8) },
			["Left Arm"] = { CFrame = pose(0, 0, -0.20, 75, 0, -8) },
			["Right Leg"] = { CFrame = pose(0.15, 0.60, -0.46, 50, -10, 12) },
			["Left Leg"] = { CFrame = pose(-0.15, 0.28, 0.60, -56, 10, -12) },
		},
	},
	{
		Time = 0.52,
		Name = "OvershootBounce",
		Poses = {
			Torso = { CFrame = pose(0, 0.14, -0.08, 8, 0, 0), EasingStyle = Enum.PoseEasingStyle.Cubic, EasingDirection = Enum.PoseEasingDirection.InOut },
			Head = { CFrame = pose(0, 0, 0, -6, 0, 0) },
			["Right Arm"] = { CFrame = pose(0, 0, 0, -14, 0, 10) },
			["Left Arm"] = { CFrame = pose(0, 0, 0, -14, 0, -10) },
			["Right Leg"] = { CFrame = pose(0, 0.05, 0, -6, 0, 6) },
			["Left Leg"] = { CFrame = pose(0, 0.05, 0, -6, 0, -6) },
		},
	},
	{
		Time = 0.72,
		Name = "Recovery",
		Markers = { { Name = "Recovery" } },
		Poses = {
			Torso = { CFrame = CFrame.identity },
			Head = { CFrame = CFrame.identity },
			["Right Arm"] = { CFrame = CFrame.identity },
			["Left Arm"] = { CFrame = CFrame.identity },
			["Right Leg"] = { CFrame = CFrame.identity },
			["Left Leg"] = { CFrame = CFrame.identity },
		},
	},
}

local recording = ChangeHistoryService:TryBeginRecording("BuildR6Animation_" .. ANIMATION_NAME, "Build R6 KeyframeSequence")
local ok, err = pcall(function()
	local targetParent = resolveSaveFolder()
	local existing = targetParent:FindFirstChild(ANIMATION_NAME)
	if existing then
		existing:Destroy()
	end

	local seq = Instance.new("KeyframeSequence")
	seq.Name = ANIMATION_NAME
	seq.Priority = PRIORITY
	seq.Loop = LOOP

	for _, kfSpec in ipairs(KEYFRAMES) do
		buildKeyframe(kfSpec).Parent = seq
	end

	seq.Parent = targetParent
	Selection:Set({ seq })
	print(string.format(
		"[BuildR6Animation] Saved '%s' to %s. Select the R6 rig -> Avatar > Animation Editor -> Load '%s' to preview or Publish to Roblox.",
		ANIMATION_NAME,
		targetParent:GetFullName(),
		ANIMATION_NAME
	))
end)

if recording then
	ChangeHistoryService:FinishRecording(
		recording,
		ok and Enum.FinishRecordingOperation.Commit or Enum.FinishRecordingOperation.Cancel
	)
end
if not ok then
	error(err)
end
```
