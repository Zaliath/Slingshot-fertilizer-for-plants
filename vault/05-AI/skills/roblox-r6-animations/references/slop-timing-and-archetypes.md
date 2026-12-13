# High-Dopamine R6 Timing & 6 Viral Archetypes

## 1. Frame Budget Table (60 FPS Reference)

| Beat | Frames | Seconds | Easing | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **1. Idle / Start** | `0` | `0.00s` | — | Neutral or clean loop anchor |
| **2. Anticipation** | `8–16f` | `0.13s–0.27s` | `Quad InOut` / `Cubic Out` | Squash down, coil torso opposite to strike, wind active arm back |
| **3. Action Snap** | `2–4f` | `0.03s–0.07s` | `Linear` or `Cubic Out` | Snap through full body; extreme forward/twist silhouette (`"Snap"` marker) |
| **4. Hitstop Hold** | `3–5f` | `0.05s–0.08s` | `Constant` or `Linear` | Freeze or `2–4°` micro-recoil shiver at contact (`"Impact"` marker) |
| **5. Bouncy Overshoot** | `6–12f` | `0.10s–0.20s` | `Cubic Out` / `Back Out` | Push `12%` past settle, then snap back slightly (`"FollowThrough"`) |
| **6. Recovery** | `10–18f` | `0.17s–0.30s` | `Cubic InOut` | Settle smoothly back to neutral (`"Recovery"` marker) |

---

## 2. Six Proven Viral R6 Archetypes (Using `pose(x, y, z, rx, ry, rz)`)

### Archetype 1: Heavy Overhead Slam / Ban Hammer (`@the.forgotten.uni` style)
- `0.00s`: Neutral (`CFrame.identity`)
- `0.18s` (`"WindUp"`): Crouch & cock overhead — `Torso (0, -0.55, 0.15, 18, 0, 0)`, `Right Arm (0, 0.15, 0, 155, 0, 12)`, `Left Arm (0, 0.15, 0, 155, 0, -12)`, `Right Leg (0.15, 0.45, -0.3, 42, -8, 12)`, `Left Leg (-0.15, 0.45, 0.25, -32, 8, -12)`
- `0.28s`: Airborne apex tuck — `Torso (0, 2.2, -0.2, 26, 0, 0)`, arms stretched high `+168°`, legs tucked `Right Leg (0, 0.5, -0.5, 55, 0, 10)`, `Left Leg (0, 0.5, -0.5, 55, 0, -10)`
- `0.33s` (`"Impact"` — 3-frame snap down!): Deep lunge slam — `Torso (0, -0.85, -0.65, -42, 0, 0)`, `Head (0, 0, 0, 32, 0, 0)`, `Right Arm (0, 0, -0.2, 72, 0, 8)`, `Left Arm (0, 0, -0.2, 72, 0, -8)`, `Right Leg (0.15, 0.65, -0.5, 52, -10, 12)`, `Left Leg (-0.15, 0.3, 0.65, -58, 10, -12)`
- `0.40s`: Hitstop shiver (`+3°` torso recoil)
- `0.52s`: Bouncy lift overshoot (`Torso (0, 0.15, -0.1, 8, 0, 0)`)
- `0.72s` (`"Recovery"`): Return to `CFrame.identity`

### Archetype 2: Fast Horizontal Cleave / Warhammer Lunge (`@nortaxzz` style)
- `0.00s`: Neutral
- `0.14s` (`"WindUp"`): Deep right coil — `Torso (0, -0.45, 0.2, 8, -48, -10)`, `Head (0, 0, 0, 0, 42, 8)`, `Right Arm (0, 0, 0.1, -35, -35, 65)`, `Left Arm (0, 0, -0.2, 55, 25, -35)`, `Right Leg (0.1, 0.35, 0.2, -28, -20, 15)`, `Left Leg (-0.1, 0.35, -0.25, 32, 15, -15)`
- `0.19s` (`"Impact"` — 3-frame whip across!): Full left twist lunge — `Torso (0, -0.35, -0.55, -26, 54, 12)`, `Head (0, 0, 0, 18, -45, -10)`, `Right Arm (0, 0, -0.25, 95, 52, -22)`, `Left Arm (0, 0, 0.2, -48, -20, -45)`, `Right Leg (0.1, 0.35, -0.35, 42, 10, 14)`, `Left Leg (-0.1, 0.2, 0.45, -46, -15, -14)`
- `0.26s`: Hitstop hold (`+4°` yaw overshoot to `58°`)
- `0.38s`: Spring rebound (`Torso` back to `18°` yaw)
- `0.56s` (`"Recovery"`): Neutral

### Archetype 3: Slingshot / Launcher Draw & Snap Release
- `0.00s`: Neutral
- `0.18s` (`"WindUp"`): Lean back & pull draw — `Torso (0, -0.3, 0.3, 18, -28, -6)`, `Head (0, 0, 0, -12, 28, 4)`, `Left Arm (0, 0, -0.15, 92, 12, -10)`, `Right Arm (0, 0, 0.1, 82, -45, 35)`
- `0.23s` (`"Impact"` — 3-frame snap release!): Forward snap + comical hop — `Torso (0, 0.35, -0.25, -14, 18, 5)`, `Right Arm (0, 0, 0.15, -38, -20, 48)` (snaps back past hip!), `Left Arm (0, 0, -0.1, 98, 5, -18)`
- `0.34s`: Bouncy landing crouch (`Torso (0, -0.38, 0, -8, 0, 0)`)
- `0.52s` (`"Recovery"`): Neutral

### Archetype 4: Comical High-Dopamine Rare-Pull / Victory Hop
- `0.00s`: Neutral
- `0.12s` (`"WindUp"`): Cartoon squash crouch — `Torso (0, -0.65, 0, -15, 0, 0)`, arms tucked back `-45°`, legs tucked `+45°` / `-35°`
- `0.24s` (`"Impact"`): Star-jump apex — `Torso (0, 2.4, 0, 12, 0, 0)`, `Right Arm` flared `(0, 0, 0, 20, 0, 138)`, `Left Arm` flared `(0, 0, 0, 20, 0, -138)`, `Right Leg (0, 0.2, 0, -10, 0, 32)`, `Left Leg (0, 0.2, 0, -10, 0, -32)`
- `0.38s`: Squash bounce #1 (`Torso (0, -0.4, 0, -10, 0, 0)`)
- `0.48s`: Micro-hop #2 (`Torso (0, 0.55, 0, 4, 0, 0)`)
- `0.62s` (`"Recovery"`): Neutral

### Archetype 5: Dash / Haymaker Burst Lunge (`@fadewhizz` style)
- `0.00s` -> `0.12s` (`"WindUp"`): Low sprinter coil (`Torso (0, -0.6, 0.25, -28, -45, -12)`, `Right Arm` cocked back `-65°`)
- `0.17s` (`"Impact"`): Extreme horizontal rocket punch — `Torso (0, -0.25, -0.7, -46, 38, 8)`, `Right Arm (0, 0, -0.3, 105, 18, 0)`, `Left Arm (0, 0, 0.25, -62, 0, -32)`, `Left Leg` trailing `-68°`
- `0.30s` -> `0.52s` (`"Recovery"`): Hard heel-dig skid then upright settle

### Archetype 6: Levitating RNG / Boss Channeling Idle (`Loop = true`)
- `0.00s`: `Torso (0, 1.4, 0, 6, 0, 0)`, `Right Arm (0, 0, 0, 18, 0, 46)`, `Left Arm (0, 0, 0, 18, 0, -46)`, `Right Leg (0, 0.1, -0.1, 14, 0, 10)`, `Left Leg (0, 0.2, 0.1, -18, 0, -10)`
- `0.65s`: Apex float `Torso (0, 2.05, 0, 10, 0, 0)`, arms slightly higher `±56°`, `Head` tilted `+8°`
- `1.30s`: Exact copy of `0.00s` keyframe for seamless loop
