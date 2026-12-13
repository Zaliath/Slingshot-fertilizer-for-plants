# R6 Rig Motor6D Math, `C0`/`C1` Table & Axis Cheat Sheet

## 1. Standard R6 `Motor6D` Defaults

| Joint (`Motor6D.Name`) | `Part0` | `Part1` | Default `C0` | Default `C1` | Shared Rotation `R` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `RootJoint` | `HumanoidRootPart` | `Torso` | `CFrame.new(0, 0, 0) * Angles(-90°, 0, 180°)` | `CFrame.new(0, 0, 0) * Angles(-90°, 0, 180°)` | `Angles(-90°, 0, 180°)` |
| `Neck` | `Torso` | `Head` | `CFrame.new(0, 1, 0) * Angles(-90°, 0, 180°)` | `CFrame.new(0, -0.5, 0) * Angles(-90°, 0, 180°)` | `Angles(-90°, 0, 180°)` |
| `Right Shoulder` | `Torso` | `Right Arm` | `CFrame.new(1, 0.5, 0) * Angles(0, 90°, 0)` | `CFrame.new(-0.5, 0.5, 0) * Angles(0, 90°, 0)` | `Angles(0, 90°, 0)` |
| `Left Shoulder` | `Torso` | `Left Arm` | `CFrame.new(-1, 0.5, 0) * Angles(0, -90°, 0)` | `CFrame.new(0.5, 0.5, 0) * Angles(0, -90°, 0)` | `Angles(0, -90°, 0)` |
| `Right Hip` | `Torso` | `Right Leg` | `CFrame.new(1, -1, 0) * Angles(0, 90°, 0)` | `CFrame.new(0.5, 1, 0) * Angles(0, 90°, 0)` | `Angles(0, 90°, 0)` |
| `Left Hip` | `Torso` | `Left Leg` | `CFrame.new(-1, -1, 0) * Angles(0, -90°, 0)` | `CFrame.new(-0.5, 1, 0) * Angles(0, -90°, 0)` | `Angles(0, -90°, 0)` |

---

## 2. Why `toJointSpace` Works for Every R6 Joint

Because `C0 = T0 * R` and `C1 = T1 * R` share the exact same orientation `R`, setting:

```lua
Pose.CFrame = R:Inverse() * charDelta * R
```

yields:

```
Part1 = Part0 * (T0 * R) * (R^-1 * charDelta * R) * (R^-1 * T1^-1)
      = Part0 * T0 * charDelta * T1^-1
```

`R` cancels cleanly on both sides! That lets you author **every** R6 limb pose in
character-local space (`+X` = right, `+Y` = up, `-Z` = forward) instead of
fighting rotated joint axes.

```lua
local JOINT_ROT: { [string]: CFrame } = {
	Torso = CFrame.Angles(math.rad(-90), 0, math.rad(180)),
	Head = CFrame.Angles(math.rad(-90), 0, math.rad(180)),
	["Right Arm"] = CFrame.Angles(0, math.rad(90), 0),
	["Left Arm"] = CFrame.Angles(0, math.rad(-90), 0),
	["Right Leg"] = CFrame.Angles(0, math.rad(90), 0),
	["Left Leg"] = CFrame.Angles(0, math.rad(-90), 0),
}

local function pose(x: number, y: number, z: number, rxDeg: number, ryDeg: number, rzDeg: number): CFrame
	return CFrame.new(x, y, z) * CFrame.Angles(math.rad(rxDeg), math.rad(ryDeg), math.rad(rzDeg))
end

local function toJointSpace(partName: string, charDelta: CFrame): CFrame
	local r = JOINT_ROT[partName] or CFrame.identity
	return r:Inverse() * charDelta * r
end
```

---

## 3. Character-Space Sign Cheat Sheet (With `toJointSpace`)

Assuming standard Roblox character facing (`-Z` = forward, `+X` = right, `+Y` = up):

- **Pitch (`rxDeg` around character X-axis)**:
  - **`+rxDeg` (positive)**: tilts part **backward** / raises arm/leg **forward** (`+45°` raises arm straight forward; `+90°` points arm straight forward horizontally). Wait—verify right-hand rule around `+X` (right): curling fingers from `+Y` (up) toward `+Z` (back) means **`+rxDeg` rotates `+Y` toward `+Z` (backward)** and **`-Z` (forward) toward `+Y` (up)**!
    - For `Torso`: **`-rxDeg` leans forward**, **`+rxDeg` leans back**.
    - For `Head`: **`-rxDeg` looks down**, **`+rxDeg` looks up**.
    - For `Arms` & `Legs` (hanging down along `-Y`): rotating `-Y` forward (`-Z`) is **`+rxDeg`**! So **`+rxDeg` swings arm/leg FORWARD**, **`-rxDeg` swings arm/leg BACKWARD**. (`+150°` raises arm high overhead!).
- **Yaw (`ryDeg` around character Y-axis)**:
  - **`+ryDeg`**: twists/turns to the character's **LEFT**; **`-ryDeg`**: twists to the character's **RIGHT**.
- **Roll (`rzDeg` around character Z-axis)**:
  - Right-hand rule around `+Z` (backward): rotating `+Y` toward `-X` (left) is **`+rzDeg`**, and `-Y` toward `+X` (right) is **`+rzDeg`**.
  - For `Torso` / `Head`: **`+rzDeg` tilts LEFT**, **`-rzDeg` tilts RIGHT**.
  - For `Right Arm` (hanging `-Y`): **`+rzDeg` flares Right Arm OUTWARD** (T-pose at `+90°`).
  - For `Left Arm` (hanging `-Y`): **`-rzDeg` flares Left Arm OUTWARD** (T-pose at `-90°`).

---

## 4. Crouch & Jump Leg-Planting Compensation

Because R6 legs have no knee joints, dropping `Torso` by `y = -0.5` pushes the
bottom of straight legs `0.5` studs into the floor unless you lift/angle the legs
inside `Torso` space:

- **Quick Grounded Crouch**: When `Torso` drops by `dy` (e.g. `-0.45`), lift both
  legs by `+0.35` to `+0.45` in `pose(...)` and angle them out/forward
  (`Right Leg`: `pose(0.15, 0.4, -0.25, 35, -10, 12)`, `Left Leg`: `pose(-0.15, 0.4, 0.2, -30, 10, -12)`).
- **Grounded Wide Stance**: Angle `Right Leg` `rzDeg = +14` and `Left Leg` `rzDeg = -14`
  with small `y = +0.08` lift so feet sit flush on the baseplate.

## 5. Custom Weapon / Tool `Motor6D` Tip

For hammers, swords, or slingshots, attach a `Motor6D` (`Part0 = Right Arm`,
`Part1 = Weapon.Handle`) rather than relying only on static `Tool.Grip`, then add
a child `Pose` named `WeaponHandle` under `Right Arm` in `Keyframe`s so the
weapon spins, snaps, and recoils independently during hitstop.
