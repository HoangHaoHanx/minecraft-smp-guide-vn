<div align="center">

# 🧭 MODERN MINECRAFT SMP SERVER GUIDE & CLEAN STARTER BLUEPRINT (`1.21.6+` / `26.3`)

![PaperMC](https://img.shields.io/badge/Core-PaperMC_%7C_LeafMC_1.21.6%2B_%2F_26.3-22c55e?style=for-the-badge)
![Java](https://img.shields.io/badge/JDK-Java_21_%7C_GraalVM_25-3b82f6?style=for-the-badge)
![UI](https://img.shields.io/badge/Native_Dialog_API-Mobile_%26_Desktop_Ready-a855f7?style=for-the-badge)
![Crossplay](https://img.shields.io/badge/Crossplay-Java_%2B_Mobile_Launchers_%2B_Bedrock-f59e0b?style=for-the-badge)
![CI](https://github.com/HoangHaoHanx/minecraft-smp-guide-vn/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-0ea5e9?style=for-the-badge)

**A battle-tested engineering handbook and clean open-source boilerplate for building modern Minecraft SMP servers optimized for both Desktop PCs and Mobile Launchers (Zalith, Horizon, PojavLauncher, Bedrock):**  
HUD-Isolated Waiting Lobby • **Paper Native Dialog UI with Mobile/Desktop Routing** • Dual-Format Resource Packs (`items/*.json` + `models/item/*.json`) • **Cloudflare HTTP 429-Safe ForcePack Setup** • Inflation-Resistant Economy & **20.0 TPS Tuning**

</div>

---

## 📌 Table of Contents

1. [🏗️ Modern SMP Entry & Multi-World Architecture](#️-1-modern-smp-entry--multi-world-architecture)
2. [🌟 Server Design & UI Inspirations](#-2-server-design--ui-inspirations)
3. [📦 Verified Official Plugin Sources (Zero Unsafe Leaks)](#-3-verified-official-plugin-sources-zero-unsafe-leaks)
4. [📚 Deep-Dive Engineering Chapters (`docs/`)](#-4-deep-dive-engineering-chapters-docs)
5. [🗂️ Clean Starter Boilerplate Structure (`examples/`)](#️-5-clean-starter-boilerplate-structure-examples)
6. [🛠️ 5 Classic SMP Pitfalls & Permanent Fixes](#️-6-5-classic-smp-pitfalls--permanent-fixes)
7. [🚀 15-Minute Quickstart Roadmap](#-7-15-minute-quickstart-roadmap)
8. [👥 Credits & Authorship](#-8-credits--authorship)

---

## 🏗️ 1. Modern SMP Entry & Multi-World Architecture

Instead of dropping unauthenticated players straight into your Survival world before their Resource Pack loads (exposing base coordinates, risking mob deaths, and cluttering the screen with Chat, Scoreboards, and BossBars), this architecture routes connections through an **Isolated Waiting Lobby (`lobby`)**:

```mermaid
flowchart TD
    A["Player Connects to Server"] --> B["Save Previous Survival Coords & Move to Isolated 'lobby'"]
    B --> C["Silence Chat, TAB Scoreboard & BossBars Inside Waiting Lobby"]
    C --> D["ForcePack Delivers Resource Pack (Cloudflare HTTP 429-Safe)"]
    D --> E{"Pre-Auth Device Picker"}
    E -->|"Mobile (Zalith / Horizon / Pojav)"| F["Frameless Native Login / Register UI (No Heavy Book Bitmap)"]
    E -->|"Desktop PC"| G["Graphical Custom-Font Book Login / Register UI"]
    F --> H["Touch-Safe Native ActionButton Mode Selector"]
    G --> I["3D Banner Card Mode Selector + Quick Switch Button"]
    H --> J["Teleport to Survival SMP / PvP Arena & Restore Chat + Scoreboard + BossBars"]
    I --> J
```

---

## 🌟 2. Server Design & UI Inspirations

The architectural patterns and UX workflows documented in this repository draw inspiration from several leading modern Minecraft networks (all code, configs, and assets in this repo are written **100% from scratch** as clean educational examples):

- **[Hoplite (`hoplite.gg`)](https://hoplite.gg/)**:
  - Inspired the **client-side blackout waiting capsule** (`3x4x3` black concrete room with hidden players) and the **dark obsidian 3D-card Game Mode Selector** featuring live player counts and a clean bottom action bar.
- **NewGen SMP & Modern RPG Survival Networks**:
  - Inspired the **strict Resource-Pack-first pipeline** (preventing premature English auth popups during pack loading) and the **2-page open royal book graphical authentication flow** built on Paper's Native Dialog API.
- **[DonutSMP (`donutsmp.net`)](https://donutsmp.net/)**:
  - Inspired the **minimalist, mobile-friendly Scoreboard & HUD philosophy** (compact 7–9 line sidebar without wide `&m` strikethrough bars overlapping touch controls), **fast Survival + PvP Arena loop**, **15-second Combat-Tag anti-escape rules**, and **tax-balanced economy sinks**.
- **[Origin Realms](https://originrealms.com/) & [MCC Island](https://mccisland.net/)**:
  - Inspired **vanilla-native custom font bitmap UI engineering** (`ascent <= 8` scissor-safe sprites, positive/negative pixel spacer providers `\uF801..\uF82C`) and **dual-version custom item pipelines** requiring zero client mods.

---

## 📦 3. Verified Official Plugin Sources (Zero Unsafe Leaks)

> [!CAUTION]
> **Never** download plugins from "leaked/cracked" forums — injected malware (`Hostflow`, `Fractureiser`, or backdoor op-grants) is the #1 cause of compromised Minecraft servers. Every core plugin below is **free/open-source** from its official upstream source:

| Category | Plugin / Software | Official Download Source | Production Note |
| :--- | :--- | :--- | :--- |
| **Server Core** | `PaperMC` (`1.21.6+` / `26.3`) | [papermc.io/downloads/paper](https://papermc.io/downloads/paper) | Official upstream core with Native Dialog API support. |
| **High-Perf Fork** | `LeafMC` | [leafmc.one](https://www.leafmc.one/) • [GitHub](https://github.com/Winds-Studio/Leaf) | Async pathfinding & tracker optimizations for larger player counts. |
| **Multi-World** | `Multiverse-Core` + `VoidGen` | [Multiverse (Modrinth)](https://modrinth.com/plugin/multiverse-core) • [VoidGen (Modrinth)](https://modrinth.com/plugin/voidgen) | Isolates zero-RAM void `lobby` from `world` and `arena`. |
| **Authentication** | `AuthMeReloaded` (`6.0+`) | [GitHub](https://github.com/AuthMe/AuthMeReloaded) • [CodeMC CI](https://ci.codemc.io/job/AuthMe/job/AuthMeReloaded/) | Set `SaveQuitLocation: false` & `hideChat: true` for lobby flow. |
| **Resource Pack** | `ForcePack` | [Modrinth](https://modrinth.com/plugin/forcepack) • [GitHub](https://github.com/SamB440/ForcePack) | Set `generate-hash: false` & `verify: false` with precomputed SHA-1. |
| **Permissions** | `LuckPerms` | [luckperms.net](https://luckperms.net/download) • [Modrinth](https://modrinth.com/plugin/luckperms) | Industry-standard group, prefix, and meta permission engine. |
| **Economy & Core** | `Vault` + `EssentialsX` | [EssentialsX](https://essentialsx.net/downloads.html) • [Vault (SpigotMC)](https://www.spigotmc.org/resources/vault.34315/) | Economy bridge, warps, spawn, and base admin commands. |
| **Player Shops** | `QuickShop-Hikari` | [Modrinth](https://modrinth.com/plugin/quickshop-hikari) • [GitHub](https://github.com/Ghost-chu/QuickShop-Hikari) | Async chest-shop trading with built-in tax & protection hooks. |
| **Scoreboard / Tab** | `TAB` + `PlaceholderAPI` | [TAB (Modrinth)](https://modrinth.com/plugin/tab-was-taken) • [PAPI (Modrinth)](https://modrinth.com/plugin/placeholderapi) | Use `display-condition: '%world%!=lobby'` to keep lobby clean. |
| **World Pre-Gen** | `Chunky` + `BetterRTP` | [Chunky (Modrinth)](https://modrinth.com/plugin/chunky) • [BetterRTP (Modrinth)](https://modrinth.com/plugin/betterrtp) | Pre-generate a `5000`-block radius with `Chunky` before launch. |
| **Scripting** | `Skript` | [GitHub Releases](https://github.com/SkriptLang/Skript/releases) | Fast custom gameplay mechanics without recompiling jars. |
| **Multi-Version** | `ViaVersion` + `ViaBackwards` | [ViaVersion (Modrinth)](https://modrinth.com/plugin/viaversion) • [ViaBackwards (Modrinth)](https://modrinth.com/plugin/viabackwards) | Lets older Java clients join; fall back to chat auth for `< 1.21.6`. |
| **Bedrock Bridge** | `GeyserMC` + `Floodgate` | [geysermc.org/download](https://geysermc.org/download) | Optional Bedrock crossplay; detect via `FloodgateApi`. |

---

## 📚 4. Deep-Dive Engineering Chapters (`docs/`)

- 📖 **[Chapter 1 — Multi-World Architecture & Isolated Waiting Lobby](docs/01-multi-world-and-waiting-lobby.md)**: Separating `lobby` / `world` / `arena`, persisting and restoring exact Survival coordinates, client-side blackout capsules (`sendBlockChange`), and hiding Chat, Scoreboards, and BossBars until mode entry.
- 📖 **[Chapter 2 — Paper Native Dialog UI for Mobile & Desktop](docs/02-native-dialog-ui-mobile-and-desktop.md)**: Pre-auth Mobile vs. Desktop routing, the `ascent <= 8` rule against `ScrollableLayout (y = 33)` top-scissor clipping, preserving client pixel-font packs (`font = null`, `bold = false`), and safe Android `Back`-key recovery without wiping password input.
- 📖 **[Chapter 3 — Dual-Format Resource Packs & Anti-429 ForcePack Delivery](docs/03-dual-format-resource-packs-and-forcepack.md)**: Side-by-side `items/*.json` (`range_dispatch`) and `models/item/*.json` (`overrides`), Minecraft's bitmap-font advance width math, and preventing Cloudflare `HTTP 429` errors on shared hosting.
- 📖 **[Chapter 4 — Inflation-Resistant Economy, Ranks, PvP & 20.0 TPS Tuning](docs/04-economy-ranks-pvp-and-20tps-tuning.md)**: Mobile-safe Scoreboards, market tax sinks, 15-second PvP Combat-Tagging, and `Paper` / `spigot.yml` / `Chunky` performance tuning.

---

## 🗂️ 5. Clean Starter Boilerplate Structure (`examples/`)

```text
minecraft-smp-guide-vn/
├── docs/                                      # 4 in-depth engineering chapters
├── examples/
│   ├── starter-dialog-plugin/                 # Clean Maven plugin (Java 21+, Paper Native Dialog API)
│   ├── resource-pack-template/                # Dual-format 1.20.x - 26.3 RP skeleton + SHA-1 validator
│   └── server-configs/                        # Clean configs for ForcePack, TAB, AuthMe & Skript PvP/Tax
├── tools/
│   └── lint_configs.py                        # Automated JSON, YAML & 4-space Skript syntax linter
└── .github/workflows/ci.yml                   # GitHub Actions CI verifying all templates on every push
```

Run local validation across Linux, macOS, Windows, or Android (Termux):
```bash
python3 tools/lint_configs.py
python3 examples/resource-pack-template/tools/validate_rp.py
```

---

## 🛠️ 6. 5 Classic SMP Pitfalls & Permanent Fixes

| Real-World Symptom | Root Cause | Permanent Solution |
| :--- | :--- | :--- |
| **`ForcePack` fails with `HTTP 429` on startup** | Shared hosting IPv4 is rate-limited by Cloudflare (`mc-packs.net`) during server-side hash checks. | Precompute the 40-char `SHA-1` locally, put it in `hashes`, and set `generate-hash: false` & `verify: false`. |
| **Blurred or wrong font on dialog buttons** | Server forces `.font("minecraft:default")` and `TextDecoration.BOLD = true`, smearing custom pixel-font packs. | Leave `.font(...)` unset (`null`) and set `TextDecoration.BOLD = false` on all `ActionButton` labels. |
| **Top of custom UI dialog image is sliced off** | Font bitmap `ascent > 8` extends above `DialogScreen`'s `ScrollableLayout` top scissor boundary (`y = 33`). | Declare `"ascent": 8` (or `<= 8`) for every UI sprite in `font/ui.json`. |
| **Mobile players miss card clicks or get stuck on `Back`** | Inline `ClickEvent` bitmap glyphs have finicky touch hitboxes; Android `Back` key closes waiting dialogs. | Route Mobile vs. Desktop first; use 100% native `ActionButton` menus on Mobile + reopen on camera rotation / arm-swing tap. |
| **Chat, Scoreboard & BossBar clutter the Login screen** | `TAB`, `AuthMe`, `ClearLag`, and BossBar tasks still broadcast to players standing in the waiting world. | Add `display-condition: '%world%!=lobby'` in `TAB`, set `hideChat: true` in `AuthMe`, and hide BossBars in `lobby`. |

---

## 🚀 7. 15-Minute Quickstart Roadmap

1. **Step 1**: Provision **PaperMC / LeafMC** (`1.21.6+` or `26.3`) on **JDK 21 / GraalVM 25** *(for automated cross-platform server setup, check out [Install_minecraft_server](https://github.com/HoangHaoHanx/Install_minecraft_server))*.
2. **Step 2**: Install the core plugin stack from the [Official Plugin Sources](#-3-verified-official-plugin-sources-zero-unsafe-leaks) table and create your void lobby (`/mv create lobby normal -g VoidGen`).
3. **Step 3**: Adapt the clean configurations in `examples/server-configs/` for `TAB`, `AuthMe`, and `ForcePack`.
4. **Step 4**: Build your Resource Pack from `examples/resource-pack-template/`, compute its `SHA-1` via `validate_rp.py`, and paste the hash into `ForcePack/config.yml`.
5. **Step 5**: Build `examples/starter-dialog-plugin/` with `mvn package`, pre-generate a `5000`-block radius in `world` using `Chunky`, and open your server!

---

## 👥 8. Credits & Authorship

- **Project Owner & Lead Author**: **[HoangHaoHanx](https://github.com/HoangHaoHanx)**
- **AI Engineering & Documentation Assistant**: **Google Antigravity** *(Agentic AI Coding Assistant designed by the Google DeepMind team)*

---

## 📄 License

Released under the **[MIT License](LICENSE)** — free to study, adapt, and build upon for your own Minecraft community. If this guide helped you build a cleaner server, consider leaving a **⭐ Star**!
