---
name: roblox-r6-animations
description: >-
  Create snappy, exaggerated, high-dopamine Roblox R6 character animations
  (Torso, Head, Left Arm, Right Arm, Left Leg, Right Leg via Motor6D C0/C1
  transforms) tailored for viral Roblox slop, battlegrounds, RNG, and simulator
  games. Always outputs ready-to-run Roblox Studio Command Bar Luau scripts
  that build and save KeyframeSequence instances directly into ServerStorage or
  a selected rig's AnimSaves.
---

# Roblox R6 Animations (`roblox-r6-animations`)

Build exaggerated, readable, high-impact R6 animations with clear anticipation,
1–2 frame action snaps, bouncy overshoot, and built-in `KeyframeMarker`s so
VFX and camera juice lock onto every hit.

## Target R6 Rig & Joint Hierarchy

Standard R6 `Pose` nesting inside each `Keyframe` (matching `Motor6D` `Part0 -> Part1`):

- `HumanoidRootPart` (root `Pose`, `Weight = 0` or `1`, holds `Torso` as child)
  - `Torso` (`RootJoint`: `HumanoidRootPart -> Torso`)
    - `Head` (`Neck`: `Torso -> Head`)
    - `Right Arm` (`Right Shoulder`: `Torso -> Right Arm`)
    - `Left Arm` (`Left Shoulder`: `Torso -> Left Arm`)
    - `Right Leg` (`Right Hip`: `Torso -> Right Leg`)
    - `Left Leg` (`Left Hip`: `Torso -> Left Leg`)

## Critical R6 `Pose.CFrame` Joint-Space Rule

In Roblox, `Pose.CFrame` drives `Motor6D.Transform`:
`Part1.CFrame = Part0.CFrame * C0 * Pose.CFrame * C1:Inverse()`.

Because every default R6 `Motor6D` has a non-identity rotation `R` shared by both
`C0` and `C1` (`RootJoint`/`Neck` rotated `(-90°, 0, 180°)`; `Right` joints
rotated `(0, +90°, 0)`; `Left` joints rotated `(0, -90°, 0)`), writing raw Euler
angles directly into `Pose.CFrame` flips or twists limbs sideways.

**Always convert intuitive character-space deltas** (`+X` right, `+Y` up, `-Z`
forward; `+rx` pitch up/back, `-rx` pitch forward/down, `+ry` yaw left, `+rz`
roll counter-clockwise) using:

```lua
toJointSpace(jointName, charDelta) = R:Inverse() * charDelta * R
```

See [r6-rig-math-and-joints.md](./references/r6-rig-math-and-joints.md) for the
complete `C0`/`C1` table, sign cheat sheet, crouch leg compensation (so feet
don't sink into the floor), and tool handle `Motor6D` notes.

## High-Dopamine "Slop" Timing & Pose Rules

Derived from our R6 showcase analysis (`@nortaxzz`, `@the.forgotten.uni`,
`@brookz34`, `@vurkkdev` — see [slop-timing-and-archetypes.md](./references/slop-timing-and-archetypes.md)):

1. **Clear Silhouette Anticipation (`0.12s–0.30s`)**:
   Drop `Torso` (`y = -0.35..-0.65`), twist shoulders `±28°–48°`, widen/bend legs
   to compensate for torso drop, and cock the active arm behind the silhouette.
2. **1–2 Frame Action Snap (`0.03s–0.06s`, `Linear` / `Cubic Out`)**:
   Drive through the whole spine—snap `Torso` forward/twisted into the target,
   counter-swing the off-arm back for silhouette readability, and kick the trail
   leg back.
3. **Impact Hold / Micro-Recoil (`0.04s–0.08s`)**:
   Add a 2–4 frame hold with a subtle `2°–4°` recoil kick and attach a
   `KeyframeMarker` named `"Impact"` so `roblox-vfx-juice` can trigger hitstop,
   FOV punch, and screen shake on the exact contact frame.
4. **Bouncy Overshoot / Follow-Through (`0.10s–0.22s`)**:
   Push `10%–18%` past the settle pose, then rebound once (`Cubic Out` / manual
   2-keyframe spring bounce) so limbs feel snappy and cartoonish instead of stiff.
5. **Clean Recovery (`0.15s–0.30s`, `Cubic InOut`)**:
   Return smoothly to neutral (`CFrame.identity`) or loop-start pose.

### "No Cheeks Animation" Anti-Patterns (Never Do These)

- Never animate arms while leaving `Torso` at `CFrame.identity` (looks robotic).
- Never leave `Left Leg` and `Right Leg` frozen during swings, lunges, or jumps.
- Never space all keyframes evenly with flat `Linear` easing.
- Never omit `KeyframeMarker`s (`"WindUp"`, `"Snap"`, `"Impact"`, `"Recovery"`)
  on action animations.

## Mandatory Output Format — Studio Command Bar Luau Script

Whenever the user asks for an R6 animation, **always output a single
self-contained Luau Command Bar script** built from
[keyframe-builder-template.md](./references/keyframe-builder-template.md) that:

1. Wraps creation in `ChangeHistoryService:TryBeginRecording(...)` /
   `FinishRecording(...)` for clean Studio `Ctrl/Cmd+Z` undo.
2. Uses `toJointSpace` + a readable `pose(x, y, z, rx, ry, rz)` helper.
3. Saves the `KeyframeSequence` automatically:
   - If an R6 `Model` (containing `Humanoid` / `Torso`) is currently selected in
     Explorer (`Selection:Get()`), saves into `<SelectedRig>.AnimSaves` (creating
     `AnimSaves` if needed).
   - Otherwise saves into `game:GetService("ServerStorage").AnimSaves` (or
     honors a top-level `SAVE_MODE = "Auto" | "SelectedRig" | "ServerStorage"`).
   - Replaces any older sequence with the same `ANIMATION_NAME` so re-running
     tweaks stays clean.
4. Selects the generated `KeyframeSequence` in Explorer and prints exact
   instructions to open **Avatar > Animation Editor** (or publish to Roblox to
   get an `rbxassetid://`).

## Workflow & Verification Checklist

1. Pick the timing curve and pose recipe from [slop-timing-and-archetypes.md](./references/slop-timing-and-archetypes.md).
2. Author the keyframes using [keyframe-builder-template.md](./references/keyframe-builder-template.md) and [r6-rig-math-and-joints.md](./references/r6-rig-math-and-joints.md).
3. Verify:
   - Every `Keyframe` nests `HumanoidRootPart -> Torso -> {Head, Right Arm, Left Arm, Right Leg, Left Leg}` with `Weight = 1` on animated limbs (`0` on `HumanoidRootPart` unless intentionally zeroed).
   - `Loop` (`true`/`false`) and `Priority` (`Enum.AnimationPriority.Action` for skills/slams/hops, `Idle`/`Movement` for loops) are explicitly set.
   - If the animation is looping (`Loop = true`), the final keyframe matches the `0.00s` keyframe for seamless wrap.
   - `KeyframeMarker`s align cleanly with `roblox-vfx-juice` `.BindToTrack()` calls.
