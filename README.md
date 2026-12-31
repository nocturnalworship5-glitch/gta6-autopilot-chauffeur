<p align="center">
  <img src="assets/banner.jpg" alt="ViceDrive Auto-Pilot Chauffeur &amp; Safe Fast-Travel Banner" width="100%">
</p>

# ViceDrive - Auto-Pilot Chauffeur & Safe Fast-Travel

[![VISE 0.9.10+](https://img.shields.io/badge/VISE-0.9.10%2B-38bdf8?style=flat-square)](https://github.com/letilav0/VISE)
[![GTA VI 1.0.2.1](https://img.shields.io/badge/GTA%20VI-1.0.2.1-818cf8?style=flat-square)]()
[![Luau --!strict](https://img.shields.io/badge/Luau---!strict-06b6d4?style=flat-square)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e?style=flat-square)](LICENSE)

A sleek, **zero-game-file-edit** **In-Game Smartphone App (`ViceDrive`)**, **Road-Following AI Chauffeur**, and **Collision-Streamed Zero-Fall-Through Safe Fast-Travel** mod for **GTA VI (`1.0.2.1`)** powered by **VISE (`0.9.10+`)** (works seamlessly on **VODKA**, **LARP**, and other VISE-compatible runners).

> **Sit back, enjoy Leonida's radio & views while your car drives itself to your pin — or fast-travel cleanly across the entire map with your car without ever falling through the world.**

---

## Highlights

- **In-Game Smartphone App (`ViceDrive`, `Ctrl+Shift+U` + opt-in Phone Home Tile):** Native-styled multi-screen app clipped cleanly inside GTA VI's calibrated smartphone screen rect (`phone_app`). Navigate seamlessly with **Arrow Keys / Enter / Backspace** or **Xbox / PlayStation D-Pad / A / B**. (Scaleform home-grid registration is opt-in so idle gameplay runs with zero phone-hook overhead.)
- **Real Road-Following AI Chauffeur (`Ctrl+Shift+N`):** Uses binary-verified `TASK::_TASK_VEHICLE_DRIVE_TO_COORD_2` to drive your current vehicle along Leonida roads straight to your map waypoint, any curated landmark, or any saved favorite spot.
- **4 Driving Styles (`Ctrl+Shift+Y`):** Switch live between **Chill (`55 km/h`)**, **Cruise (`85 km/h`)**, **Fast (`125 km/h`)**, and **Rush (`175 km/h`)**.
- **Smart Live Trip Engine & Zero Idle Overhead:** Runs **0 native calls per frame when idle**, shows live distance + ETA countdown while active, automatically re-routes if you move your map pin mid-drive, brakes cleanly on arrival, and gives **instant manual takeover** the second you touch steering or brake.
- **Collision-Streamed Safe Fast-Travel (`Ctrl+Shift+T`):** Pre-streams destination terrain & collision (`LOAD_SCENE_START_SPHERE` + `HAS_COLLISION_LOADED_AROUND_POSITION`) and probes exact ground elevation (`WorldNav.resolve_ground_z`) so even raw 2D map waypoints (`Z = 0`) land you and your vehicle squarely on solid pavement — NEVER falling through the void.
- **10 Binary-Verified Leonida Landmarks + 5 Saved Favorites (`Ctrl+Shift+V`):** Every spot supports **Chauffeur Drive There**, **Safe Fast-Travel**, or **Set GPS Pin**, with favorites persisted across sessions via `vise.storage`.

---

## Visual Concept Showcase

*Illustrative concept previews highlighting the ViceDrive AI Chauffeur cruising experience and Leonida-wide fast-travel network.*

| In-Game ViceDrive Phone App & Active Trip HUD | 10-Landmark Leonida Safe Fast-Travel |
| :---: | :---: |
| ![ViceDrive Phone App Preview](assets/gallery/01_phone_app_preview.jpg) | ![Leonida Fast Travel](assets/gallery/02_leonida_fast_travel.jpg) |

---

## 10 Verified Leonida Destinations Included

| # | Landmark | Region | Actions Available |
|---|---|---|---|
| 1 | **Vice City Coast** | Vice City | Chauffeur / Safe Fast-Travel / Set GPS |
| 2 | **Eastern Metro** | Vice City | Chauffeur / Safe Fast-Travel / Set GPS |
| 3 | **Downtown Tower (184m)** | Vice City | Chauffeur / Safe Fast-Travel / Set GPS |
| 4 | **Vice Beach South** | Vice City | Chauffeur / Safe Fast-Travel / Set GPS |
| 5 | **Vice Keys West** | Vice Keys | Chauffeur / Safe Fast-Travel / Set GPS |
| 6 | **Keys Channel** | Vice Keys | Chauffeur / Safe Fast-Travel / Set GPS |
| 7 | **South Coast Beach** | South Coast | Chauffeur / Safe Fast-Travel / Set GPS |
| 8 | **Grassrivers Edge** | South Coast | Chauffeur / Safe Fast-Travel / Set GPS |
| 9 | **Port Gellhorn** | Port Gellhorn | Chauffeur / Safe Fast-Travel / Set GPS |
| 10 | **Mt. Kalaga Peak (154m)** | North Peaks | Chauffeur / Safe Fast-Travel / Set GPS |

Plus **5 Persistent Saved Favorite Slots** (`Safehouse`, `Favorite #2`, `Scenic Spot`, `Beach Strip`, `Custom Pin`) — press `Ctrl+Shift+V` anywhere to save your exact coordinates and heading!

---

## Installation

### Requirements
- **GTA VI `1.0.2.1`** on **VODKA** or another VISE-compatible runner
- **[VISE `0.9.10+`](https://github.com/letilav0/VISE/releases)** installed in your runner directory

### Option 1: Drop-In Install (Easiest - 10 Seconds)
1. Download the complete script bundle from the **[Latest Release](https://github.com/nocturnalworship5-glitch/gta6-autopilot-chauffeur/releases/latest)**. The bundle must contain `autopilot_chauffeur.luau` and its `scripts/lib/` helper modules (`vise_helpers`, `vehicle_helpers`, `world_nav`, `menu_bridge`, `phone_app`, and `game_ui`).
2. Copy the complete bundle into your runner's `scripts\` folder (e.g. `E:\VODKA\scripts\`), preserving the `scripts\lib\` subdirectory.

Do not install only `autopilot_chauffeur.luau` into a clean VISE/Vodka Continued directory: the script imports the helper modules above and will not load without them.
3. Launch the game - VISE loads it automatically!

### Option 2: Official VISE `.vmod` Package Install
1. Download `autopilot-chauffeur-1.0.1.vmod` from the **[Latest Release](https://github.com/nocturnalworship5-glitch/gta6-autopilot-chauffeur/releases/latest)**.
2. Install with `vise-manage`:
   ```powershell
   python tools/vise-manage.py mod install autopilot-chauffeur-1.0.1.vmod --target "E:\VODKA"
   ```

### Uninstall / Disable
- Toggle off anytime in **VODKA Launcher -> Mods -> VISE -> Scripts**, or remove `scripts\autopilot_chauffeur.luau`. Unload automatically clears any active driving task, streaming focus, and phone home tile cleanly.

---

## Controls

All shortcuts use DLSS Frame Generation focus-safe `Ctrl+Shift` combos (never triggers Windows `Alt` system-menu focus bounces or overlaps with normal driving, `discord_rpc.luau`, [Golden Hour & Neon Vice Lighting Director](https://github.com/nocturnalworship5-glitch/gta6-golden-hour-director), or [Adaptive FPS Guardian](https://github.com/nocturnalworship5-glitch/gta6-adaptive-fps-guardian)).

| Shortcut | Action |
|---|---|
| `Ctrl + Shift + U` | Open / Close **ViceDrive In-Game Phone App** (non-FG DX12 overlay) |
| `Ctrl + Shift + N` | Start / Stop **AI Chauffeur** to Active Map Waypoint |
| `Ctrl + Shift + Y` | Cycle **Driving Style** (`Chill -> Cruise -> Fast -> Rush`) |
| `Ctrl + Shift + T` | **Safe Fast-Travel** to Active Map Waypoint (brings car safely) |
| `Ctrl + Shift + V` | **Save Current Location** to Active Favorite Slot (`1..5`) |
| `W / A / S / D` or Stick | **Instant Manual Takeover** while Chauffeur is driving |

### Inside the ViceDrive Phone App (`Ctrl+Shift+U`)
- **Keyboard:** `Up / Down` select row, `Left / Right` switch style/toggle, `Enter` activate, `Backspace` go back / close.
- **Controller:** `D-Pad Up / Down` select, `D-Pad Left / Right` switch, `A / Cross` activate, `B / Circle` go back / close.

### In-Game Menus
- **`vise-menu` -> Extensions -> ViceDrive Auto-Pilot & Warp**: Quick toggles, styles, and 1-click fast-travel spots.
- **VISE Overlay Control Panel**: All 10 landmarks, all 5 saved favorite slots (`Save / Drive / Warp`), and live preferences.

---

## Technical Engineering & Safety

- **`--!strict` Luau** passing `vise-manage.py validate --strict` with **0 errors, 0 warnings**.
- **100% binary-verified GTA VI `1.0.2.1` natives** (`TASK::_TASK_VEHICLE_DRIVE_TO_COORD_2`, `TASK::CLEAR_PED_TASKS ("h,b->")`, `STREAMING::LOAD_SCENE_START_SPHERE`, `STREAMING::LOAD_SCENE_STOP`, `WorldNav.resolve_ground_z`, radian heading).
- **Strict VISE threading contract** — zero `vise.native.call` invocations outside `vise.on_tick`.
- **Multi-mod friendly** — bottom-center trip pill (only shown when active), non-overlapping overlay window (`x=40, y=460`), and listens to `vise.mods.restore_all` + `golden_hour:photo_mode`.

---

## Building the `.vmod` Package

```powershell
python tools/build_vmod.py --vise-manage "path\to\VISE\tools\vise-manage.py"
```

---

## License & Credits

- Released under the **[MIT License](LICENSE)** by **[nocturnalworship5-glitch](https://github.com/nocturnalworship5-glitch)**.
- Built on the **[VISE](https://github.com/letilav0/VISE)** Luau SDK (`phone_app`, `game_ui`, `world_nav`, `vise_helpers`, `vehicle_helpers`, `menu_bridge`).
- Contains zero copyrighted game assets or proprietary binaries.

