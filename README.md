<div align="center">

# 🧭 MODERN MINECRAFT SMP SERVER GUIDE & 50-PLUGIN STARTER BLUEPRINT (`1.21.6+` / `26.3`)

![PaperMC](https://img.shields.io/badge/Core-PaperMC_%7C_LeafMC_1.21.6%2B_%2F_26.3-22c55e?style=for-the-badge)
![Java](https://img.shields.io/badge/JDK-Java_21_%7C_GraalVM_25-3b82f6?style=for-the-badge)
![Plugins](https://img.shields.io/badge/Full_Stack-50_Production_Plugins_Documented-ec4899?style=for-the-badge)
![UI](https://img.shields.io/badge/Native_Dialog_API-Mobile_%26_Desktop_Ready-a855f7?style=for-the-badge)
![CI](https://github.com/HoangHaoHanx/minecraft-smp-guide-vn/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-0ea5e9?style=for-the-badge)

**A complete engineering handbook and clean open-source boilerplate for building a full-featured 50-plugin Minecraft SMP server optimized for both Desktop PCs and Mobile Launchers (Zalith, Horizon, PojavLauncher, Bedrock):**  
HUD-Isolated Waiting Lobby • **Paper Native Dialog UI with Mobile/Desktop Routing** • Dual-Format Resource Packs (`items/*.json` + `models/item/*.json`) • **Cloudflare HTTP 429-Safe ForcePack Setup** • Complete **50-Plugin Wiring Guide** & **20.0 TPS Tuning**

</div>

---

## 📌 Table of Contents

1. [🏗️ Modern SMP Entry & Multi-World Architecture](#️-1-modern-smp-entry--multi-world-architecture)
2. [🌟 Server Design & UI Inspirations](#-2-server-design--ui-inspirations)
3. [📦 Complete 50-Plugin Production Stack & Verified Official Sources](#-3-complete-50-plugin-production-stack--verified-official-sources)
4. [📚 5 Deep-Dive Engineering Chapters (`docs/`)](#-4-5-deep-dive-engineering-chapters-docs)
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

## 📦 3. Complete 50-Plugin Production Stack & Verified Official Sources

> [!CAUTION]
> **Never** download plugins from "leaked/cracked" sites — injected malware (`Hostflow`, `Fractureiser`, or hidden backdoors) is the #1 cause of compromised Minecraft servers. Below is the **complete 50-plugin production stack**, organized into 7 layers with official upstream links and how-to notes (see **[Chapter 5](docs/05-complete-plugin-wiring-and-setup-guide.md)** for full wiring instructions):

### 3.1. Server Core, Protocol Libraries & Profiler (8)
| Plugin / Core | Official Source | Role & Setup Tip |
| :--- | :--- | :--- |
| **`PaperMC`** / **`LeafMC`** (`1.21.6+` / `26.3`) | [papermc.io](https://papermc.io/downloads/paper) • [leafmc.one](https://www.leafmc.one/) | Core server engine with official Paper Native Dialog API support. |
| **`PacketEvents`** | [Modrinth](https://modrinth.com/plugin/packetevents) • [GitHub](https://github.com/retrooper/packetevents) | High-speed Netty packet library; match version to your exact MC protocol. |
| **`ProtocolLib`** *(Optional / Legacy)* | [GitHub](https://github.com/dmulloy2/ProtocolLib) | Legacy packet bridge only needed if an older plugin explicitly requires it. |
| **`Vault`** | [SpigotMC](https://www.spigotmc.org/resources/vault.34315/) • [GitHub](https://github.com/MilkBowl/Vault) | Universal permissions & primary `$` economy API bridge. |
| **`PlaceholderAPI`** | [Modrinth](https://modrinth.com/plugin/placeholderapi) • [GitHub](https://github.com/PlaceholderAPI/PlaceholderAPI) | Variable expansion engine for `TAB`, `DeluxeMenus`, `LPC`, and holograms. |
| **`CMILib`** | [SpigotMC](https://www.spigotmc.org/resources/cmilib.87610/) • [Zrips](https://www.zrips.net/cmilib/) | Required shared GUI/item/locale library for `Jobs Reborn`. |
| **`nightcore`** | [Modrinth](https://modrinth.com/plugin/nightcore) • [GitHub](https://github.com/nulli0n/nightcore-spigot) | Required core framework for `ExcellentCrates` v7+. |
| **`spark`** | [spark.lucko.me](https://spark.lucko.me/download) • [Modrinth](https://modrinth.com/plugin/spark) | Low-overhead CPU, tick, and GC memory profiler (`/spark profiler`). |

### 3.2. Authentication, Skins, Resource Pack & Crossplay (7)
| Plugin | Official Source | Role & Setup Tip |
| :--- | :--- | :--- |
| **`AuthMeReloaded`** (`6.0+` Paper Fork) | [GitHub](https://github.com/AuthMe/AuthMeReloaded) • [CodeMC CI](https://ci.codemc.io/job/AuthMe/job/AuthMeReloaded/) | Password authentication; set `SaveQuitLocation: false` & `hideChat: true`. |
| **`ForcePack`** | [Modrinth](https://modrinth.com/plugin/forcepack) • [GitHub](https://github.com/SamB440/ForcePack) | Resource pack enforcer; set `generate-hash: false` & `verify: false` + SHA-1. |
| **`SkinsRestorer`** | [Modrinth](https://modrinth.com/plugin/skinsrestorer) • [GitHub](https://github.com/SkinsRestorer/SkinsRestorer) | Restores skins on offline-mode servers and provides `/skin`. |
| **`ViaVersion`** | [Modrinth](https://modrinth.com/plugin/viaversion) • [Hangar](https://hangar.papermc.io/ViaVersion/ViaVersion) | Allows newer Java clients to connect seamlessly. |
| **`ViaBackwards`** | [Modrinth](https://modrinth.com/plugin/viabackwards) • [Hangar](https://hangar.papermc.io/ViaVersion/ViaBackwards) | Allows `1.20.x–1.21.5` clients to join; fall back to chat auth for `< 1.21.6`. |
| **`GeyserMC`** (`Geyser-Spigot`) | [geysermc.org/download](https://geysermc.org/download) | Translates Bedrock Edition (`19132/UDP`) connections onto Java servers. |
| **`Floodgate`** (`floodgate-spigot`) | [geysermc.org/download](https://geysermc.org/download) | Lets Bedrock players join without a paid Java account; detect via `FloodgateApi`. |

### 3.3. Multi-World, Portals, Homes & Teleportation (10)
| Plugin | Official Source | Role & Setup Tip |
| :--- | :--- | :--- |
| **`Multiverse-Core`** | [Modrinth](https://modrinth.com/plugin/multiverse-core) • [GitHub](https://github.com/Multiverse/Multiverse-Core) | Multi-world manager separating `lobby`, `world`, and `arena`. |
| **`Multiverse-Inventories`** | [Modrinth](https://modrinth.com/plugin/multiverse-inventories) | Shares inventories across `world`/`nether`/`end` while isolating `lobby`. |
| **`Multiverse-Portals`** | [Modrinth](https://modrinth.com/plugin/multiverse-portals) | Creates custom inter-world portal frames managed via Multiverse. |
| **`Multiverse-SignPortals`** | [Modrinth](https://modrinth.com/plugin/multiverse-signportals) | Redirects vanilla portals to custom destinations using `[mv]` signs. |
| **`VoidGen`** | [Modrinth](https://modrinth.com/plugin/voidgen) | Zero-block void generator (`/mv create lobby normal -g VoidGen`). |
| **`AdvancedPortals`** | [Modrinth](https://modrinth.com/plugin/advanced-portals) • [SpigotMC](https://www.spigotmc.org/resources/advanced-portals.14356/) | Trigger portals that run commands (e.g. walk into portal -> `/rtp`). |
| **`HuskHomes`** | [Modrinth](https://modrinth.com/plugin/huskhomes) • [GitHub](https://github.com/WiIIiam278/HuskHomes) | Modern `/home`, `/sethome`, `/tpa`, `/warp` & `/back` with GUI support. |
| **`BetterRTP`** | [Modrinth](https://modrinth.com/plugin/betterrtp) • [SpigotMC](https://www.spigotmc.org/resources/betterrtp-random-wild-teleport.36081/) | Safe async `/rtp` inside your pre-generated world border, avoiding claims. |
| **`EssentialsX`** | [essentialsx.net](https://essentialsx.net/downloads.html) • [Modrinth](https://modrinth.com/plugin/essentialsx) | Base economy provider, admin commands, kits; yield `/home` & `/tpa` to `HuskHomes`. |
| **`EssentialsXSpawn`** | [essentialsx.net](https://essentialsx.net/downloads.html) • [Modrinth](https://modrinth.com/plugin/essentialsx) | Manages per-group spawn points (`/setspawn` & `/spawn`). |

### 3.4. World Building, Region Flags & Player Land Claiming (4)
| Plugin | Official Source | Role & Setup Tip |
| :--- | :--- | :--- |
| **`WorldEdit`** / **`FastAsyncWorldEdit`** | [EngineHub](https://enginehub.org/worldedit) • [FAWE (Modrinth)](https://modrinth.com/plugin/fastasyncworldedit) | Schematic pasting & terrain editing (`FAWE` processes large edits off-thread). |
| **`WorldGuard`** | [EngineHub](https://enginehub.org/worldguard) • [Modrinth](https://modrinth.com/plugin/worldguard) | Protects admin hubs, `lobby`, spawn monuments, and PvP `arena` zones. |
| **`WorldGuardExtraFlags`** | [SpigotMC](https://www.spigotmc.org/resources/worldguard-extra-flags.4823/) • [GitHub](https://github.com/aromaa/WorldGuardExtraFlags) | Adds `keep-inventory`, `command-on-entry`, `glide`, and effect flags to regions. |
| **`GriefPrevention`** | [Modrinth](https://modrinth.com/plugin/griefprevention) • [GitHub](https://github.com/TechFortress/GriefPrevention) | Golden-shovel player land claiming; enable in `world`, disable in `lobby` & `arena`! |

### 3.5. Permissions, Dual Economy, Trading, Auctions, Jobs & Crates (8)
| Plugin | Official Source | Role & Setup Tip |
| :--- | :--- | :--- |
| **`LuckPerms`** | [luckperms.net](https://luckperms.net/download) • [Modrinth](https://modrinth.com/plugin/luckperms) | Group hierarchy, rank prefixes, and per-world permissions (`/lp editor`). |
| **`PlayerPoints`** | [Modrinth](https://modrinth.com/plugin/playerpoints) • [GitHub](https://github.com/Rosewood-Development/PlayerPoints) | Secondary token/shard currency (`/points`) independent of `Vault` cash. |
| **`Jobs Reborn`** | [Modrinth](https://modrinth.com/plugin/jobs-reborn) • [GitHub](https://github.com/Zrips/Jobs) | Profession leveling & daily-capped income (`Miner`, `Farmer`, `Hunter`...). |
| **`PlayerAuctions`** | [SpigotMC](https://www.spigotmc.org/resources/player-auctions.83073/) | Global GUI Auction House (`/ah`) with configurable sales tax sinks. |
| **`QuickShop-Hikari`** | [Modrinth](https://modrinth.com/plugin/quickshop-hikari) • [GitHub](https://github.com/Ghost-chu/QuickShop-Hikari) | Async physical chest shops inside player towns with claim & tax checks. |
| **`AxTrade`** | [Modrinth](https://modrinth.com/plugin/axtrade) • [SpigotMC](https://www.spigotmc.org/resources/axtrade.111505/) | Scam-proof `/trade` GUI supporting items, `Vault` money, and `PlayerPoints`. |
| **`DailyRewards`** | [Modrinth](https://modrinth.com/plugin/dailyrewards) • [SpigotMC](https://www.spigotmc.org/resources/daily-rewards.81780/) | Daily login streak GUI (`/reward`) boosting player retention. |
| **`ExcellentCrates`** | [Modrinth](https://modrinth.com/plugin/excellentcrates) • [GitHub](https://github.com/nulli0n/ExcellentCrates-spigot) | Virtual-key reward crates & preview animations (requires `nightcore`). |

### 3.6. RPG Skills, Gameplay QoL & Proximity Voice Chat (4)
| Plugin | Official Source | Role & Setup Tip |
| :--- | :--- | :--- |
| **`AuraSkills`** | [Modrinth](https://modrinth.com/plugin/auraskills) • [GitHub](https://github.com/Archy-X/AuraSkills) | RPG skills, stats, and mana abilities; set `action_bar.idle: false` to avoid HUD spam. |
| **`Veinminer`** + **`Veinminer-Enchant`** | [Modrinth](https://modrinth.com/mod/OhduvhIc) • [GitHub](https://github.com/MiraculixxT/Veinminer) • [Enchant Addon](https://modrinth.com/mod/veinminer-enchantment) | Paper plugin pair that vein-mines ores/trees only when tools carry the `VeinMiner` enchantment. |
| **`GSit`** | [Modrinth](https://modrinth.com/plugin/gsit) • [GitHub](https://github.com/Gecolay/GSit) | `/sit`, `/lay`, `/crawl` on stairs/slabs; block `/sit` inside PvP arenas! |
| **`Simple Voice Chat`** | [Modrinth](https://modrinth.com/plugin/simple-voice-chat) • [GitHub](https://github.com/henkelmax/simple-voice-chat) | In-game proximity voice chat; allocate a dedicated UDP port (separate from `Geyser`). |

### 3.7. Menus, NPCs, Holograms, HUD, Scripting & World Maintenance (11)
| Plugin | Official Source | Role & Setup Tip |
| :--- | :--- | :--- |
| **`DeluxeMenus`** | [Hangar](https://hangar.papermc.io/HelpChat/DeluxeMenus) • [Jenkins CI](https://ci.extendedclip.com/job/DeluxeMenus/) | Custom chest GUIs (`/smp` hub dashboard connecting RTP, Jobs, AH & Crates). |
| **`TAB`** (v5 / v6) | [Modrinth](https://modrinth.com/plugin/tab-was-taken) • [GitHub](https://github.com/NEZNAMY/TAB) | Compact mobile-friendly Scoreboard (`display-condition: '%world%!=lobby'`) & Tablist. |
| **`LPC`** (LuckPerms Chat) | [SpigotMC](https://www.spigotmc.org/resources/lpc-chat-formatter.68965/) | Lightweight chat formatter rendering LuckPerms `{prefix}` & hex colors. |
| **`FancyHolograms`** | [Modrinth](https://modrinth.com/plugin/fancyholograms) • [Hangar](https://hangar.papermc.io/Oliver/FancyHolograms) | Zero-tick Display-Entity floating holograms for spawn leaderboards & guides. |
| **`FancyNpcs`** | [Modrinth](https://modrinth.com/plugin/fancynpcs) • [Hangar](https://hangar.papermc.io/Oliver/FancyNpcs) | Lightweight packet/display-based interactive hub NPCs with click actions. |
| **`Citizens`** | [Jenkins CI (Free Builds)](https://ci.citizensnpcs.co/job/Citizens2/) • [SpigotMC](https://www.spigotmc.org/resources/citizens.13811/) | Full AI/pathfinding NPCs when quests or guard plugins require `Citizens` API. |
| **`InfiniteAnnouncements`** | [Modrinth](https://modrinth.com/plugin/infiniteannouncements) • [SpigotMC](https://www.spigotmc.org/resources/infiniteannouncements.84774/) | Scheduled chat/sound tips; exclude `lobby` so the login screen stays clean. |
| **`Skript`** + **`SkBee`** | [Skript (GitHub)](https://github.com/SkriptLang/Skript/releases) • [SkBee (Modrinth)](https://modrinth.com/plugin/skbee) | Fast custom event/combat scripting with strict 4-space indentation & Adventure API. |
| **`Chunky`** | [Modrinth](https://modrinth.com/plugin/chunky) • [GitHub](https://github.com/pop4959/Chunky) | Pre-generate a `5000`-block radius in `world` before opening day (`/chunky start`). |
| **`LetMeDespawn`** + **`ClearLag`** | [LetMeDespawn (Modrinth)](https://modrinth.com/plugin/letmedespawn) • [ClearLag (SpigotMC)](https://www.spigotmc.org/resources/clearlagg.68271/) | Natural despawning for item-holding mobs + safe ground-trash cleanup whitelist. |
| **`AutoUpdatePlugins`** | [Modrinth](https://modrinth.com/plugin/autoupdateplugins) • [GitHub](https://github.com/NewAmazingPVP/AutoUpdatePlugins) | Automated plugin updater — run on a staging backup before applying to production! |

> [!NOTE]
> **Auto-generated folders you may see in `plugins/` (not separate downloads):** `bStats` (plugin telemetry config), `AxAPI` (generated by `AxTrade`), `RoseGarden` (generated by `PlayerPoints`), and `FancyAnalytics` (generated by `FancyHolograms` / `FancyNpcs`). You do **not** need to download JARs for these folders.

---

## 📚 4. 5 Deep-Dive Engineering Chapters (`docs/`)

- 📖 **[Chapter 1 — Multi-World Architecture & Isolated Waiting Lobby](docs/01-multi-world-and-waiting-lobby.md)**: Separating `lobby` / `world` / `arena`, persisting and restoring exact Survival coordinates, client-side blackout capsules (`sendBlockChange`), and hiding Chat, Scoreboards, and BossBars until mode entry.
- 📖 **[Chapter 2 — Paper Native Dialog UI for Mobile & Desktop](docs/02-native-dialog-ui-mobile-and-desktop.md)**: Pre-auth Mobile vs. Desktop routing, the `ascent <= 8` rule against `ScrollableLayout (y = 33)` top-scissor clipping, preserving client pixel-font packs (`font = null`, `bold = false`), and safe Android `Back`-key recovery without wiping password input.
- 📖 **[Chapter 3 — Dual-Format Resource Packs & Anti-429 ForcePack Delivery](docs/03-dual-format-resource-packs-and-forcepack.md)**: Side-by-side `items/*.json` (`range_dispatch`) and `models/item/*.json` (`overrides`), Minecraft's bitmap-font advance width math, and preventing Cloudflare `HTTP 429` errors on shared hosting.
- 📖 **[Chapter 4 — Inflation-Resistant Economy, Ranks, PvP & 20.0 TPS Tuning](docs/04-economy-ranks-pvp-and-20tps-tuning.md)**: Mobile-safe Scoreboards, market tax sinks, 15-second PvP Combat-Tagging, and `Paper` / `spigot.yml` / `Chunky` performance tuning.
- 📖 **[Chapter 5 — Complete 50-Plugin Wiring & Step-by-Step Setup Guide](docs/05-complete-plugin-wiring-and-setup-guide.md)**: Load order, `Multiverse-Inventories` isolation, `HuskHomes` vs. `EssentialsX` alias resolution, `WorldGuard` + `GriefPrevention` layering, dual-currency commerce (`Vault` + `PlayerPoints` + `AxTrade` + `PlayerAuctions` + `QuickShop-Hikari`), `Geyser` + `Simple Voice Chat` UDP ports, `DeluxeMenus`, `Skript + SkBee`, and `LetMeDespawn` + `ClearLag` whitelists.

---

## 🗂️ 5. Clean Starter Boilerplate Structure (`examples/`)

```text
minecraft-smp-guide-vn/
├── docs/                                      # 5 in-depth engineering & plugin-wiring chapters
├── examples/
│   ├── starter-dialog-plugin/                 # Clean Maven plugin (Java 21+, Paper Native Dialog API)
│   ├── resource-pack-template/                # Dual-format 1.20.x - 26.3 RP skeleton + SHA-1 validator
│   └── server-configs/                        # Clean configs: ForcePack, TAB, AuthMe, DeluxeMenus, LPC, ClearLag & Skript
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
2. **Step 2**: Download your desired modules from the [50-Plugin Production Stack](#-3-complete-50-plugin-production-stack--verified-official-sources) (starting with core libraries `PacketEvents`, `Vault`, `PlaceholderAPI`, `CMILib`, `nightcore`) and create your void lobby (`/mv create lobby normal -g VoidGen`).
3. **Step 3**: Adapt the clean configurations in `examples/server-configs/` (`TAB`, `AuthMe`, `ForcePack`, `DeluxeMenus`, `LPC`, `ClearLag`, and `Skript`) following [Chapter 5](docs/05-complete-plugin-wiring-and-setup-guide.md).
4. **Step 4**: Build your Resource Pack from `examples/resource-pack-template/`, compute its `SHA-1` via `validate_rp.py`, and paste the hash into `ForcePack/config.yml`.
5. **Step 5**: Build `examples/starter-dialog-plugin/` with `mvn package`, pre-generate a `5000`-block radius in `world` using `Chunky`, profile with `/spark`, and open your server!

---

## 👥 8. Credits & Authorship

- **Project Owner & Lead Author**: **[HoangHaoHanx](https://github.com/HoangHaoHanx)**
- **AI Engineering & Documentation Assistant**: **Google Antigravity** *(Agentic AI Coding Assistant designed by the Google DeepMind team)*

---

## 📄 License

Released under the **[MIT License](LICENSE)** — free to study, adapt, and build upon for your own Minecraft community. If this guide helped you build a cleaner server, consider leaving a **⭐ Star**!
