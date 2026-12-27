# Chapter 5: Complete 50-Plugin SMP Stack — Wiring & Step-by-Step Setup Guide

Running 45–50 plugins together on a modern `PaperMC` (`1.21.6+` / `26.3`) server requires careful **dependency ordering, command-alias conflict resolution, UDP port planning, and world-group isolation**. This chapter walks through how to wire every layer together cleanly without plugin clashes or TPS degradation.

---

## 1. Core Libraries & Required Load Order

Install shared libraries **before** installing the gameplay plugins that depend on them:

| Library Plugin | Required By | Key Setup Note |
| :--- | :--- | :--- |
| `PacketEvents` (`packetevents-spigot`) | Packet-level anti-cheat, hologram/NPC & protocol hooks | Keep updated to match your exact Minecraft minor protocol (e.g. `2.14+` for `1.21.6+` / `26.3`). |
| `ProtocolLib` *(optional legacy)* | Older plugins compiled specifically against ProtocolLib | Skip if none of your installed plugins require it; modern Paper plugins prefer `PacketEvents`. |
| `Vault` | `EssentialsX`, `Jobs`, `PlayerAuctions`, `QuickShop-Hikari`, `AxTrade`, `TAB` | Bridges permissions & primary `$` economy; requires an economy provider (`EssentialsX`). |
| `PlaceholderAPI` | `TAB`, `DeluxeMenus`, `LPC`, `FancyHolograms`, `InfiniteAnnouncements`, `ExcellentCrates` | Run `/papi ecloud download Player`, `Vault`, `LuckPerms`, `Server`, `Statistic`, then `/papi reload`. |
| `CMILib` | `Jobs Reborn` | Required core library for `Jobs` GUIs, bossbars, and localized item names. |
| `nightcore` | `ExcellentCrates` | Core engine required by `ExcellentCrates` v7+. |
| `SkBee` | `Skript` | Adds NBT, item components, custom recipes, bound regions, and Adventure text support to `Skript`. |

---

## 2. Multi-World Isolation, Portals & Teleportation (`Multiverse` + `HuskHomes` + `BetterRTP`)

### 2.1. Preventing Inventory Leaks Across Worlds (`Multiverse-Inventories`)
When your server has an isolated `lobby`, a `world` Survival cluster, and a separate `arena` (or event world):
1. Install `Multiverse-Core` + `VoidGen` + `Multiverse-Inventories`.
2. Group `world`, `world_nether`, and `world_the_end` into a single `survival` share group in `plugins/Multiverse-Inventories/groups.yml` so players keep their items, XP, health, and ender chest across dimensions, while keeping `lobby` completely separate.

### 2.2. Hub Portals (`AdvancedPortals` / `Multiverse-Portals` & `Multiverse-SignPortals`)
- Use `WorldEdit` (`//wand`) to select a portal frame in your spawn/arena hub.
- With **`AdvancedPortals`**, bind a destination or command trigger (such as running `/rtp` when a player walks into the Wilderness portal) so players can transition smoothly without typing commands.
- **`Multiverse-SignPortals`** lets you place `[mv]` signs onto vanilla Nether portals to redirect them to specific Multiverse destinations.

### 2.3. Resolving `EssentialsX` vs. `HuskHomes` Command Overlaps
If you run both `EssentialsX` (for economy, kits, and admin utilities) and `HuskHomes` (for modern SQLite/MySQL `/sethome`, `/home`, `/tpa`, `/warp` GUIs):
- Let `HuskHomes` own `/home`, `/sethome`, `/delhome`, `/tpa`, `/tpahere`, and `/back`.
- In `plugins/Essentials/config.yml`, add `home`, `sethome`, `tpa`, `tpaccept` under `disabled-commands` so `EssentialsX` yields cleanly to `HuskHomes`.
- Configure `BetterRTP` (`plugins/BetterRTP/config.yml`) to target `world` with `MaxRadius: 4500` (slightly inside your `5000`-block `Chunky` pre-generated border) and respect `WorldGuard` & `GriefPrevention` claims.

---

## 3. Two-Tier World Protection (`WorldGuard` + `GriefPrevention`)

Use **`WorldGuard`** for admin-built landmarks and **`GriefPrevention`** for player-owned land:

1. **Admin Regions (`WorldEdit` / `FAWE` + `WorldGuard` + `WorldGuardExtraFlags`)**:
   - Protect `lobby`, `world` spawn, and `arena` using `/rg define <name>`.
   - Use **`WorldGuardExtraFlags`** to apply advanced flags such as `console-command-on-entry`, `keep-inventory`, `glide`, or `allow-block-place` inside PvP arenas without writing custom listeners.
2. **Player Land Claims (`GriefPrevention`)**:
   - Enable `ClaimsMode: Survival` **only** in `world` (`plugins/GriefPreventionData/config.yml`), and set `Disabled` for `lobby` and `arena` so players cannot claim blocks inside your PvP Arena or Waiting Lobby!

---

## 4. Dual-Currency Economy, Jobs, Trading, Auctions & Crates

A healthy SMP economy separates **earned soft currency (`Vault` `$`)** from **special event/store tokens (`PlayerPoints`)**:

1. **Income Sources (`Jobs Reborn` + `DailyRewards`)**:
   - Configure `Jobs` (`Miner`, `Woodcutter`, `Farmer`, `Hunter`, `Explorer`) with daily income caps (`economy-limit` in `Jobs/generalConfig.yml`) to prevent AFK macro hyperinflation.
   - Configure `DailyRewards` (`/reward`) with 7-day or 28-day login streaks granting starter food, claim blocks, or basic crate keys.
2. **Safe Player Commerce (`AxTrade` + `PlayerAuctions` + `QuickShop-Hikari`)**:
   - **`AxTrade`** (`/trade <player>`): Provides a dual-confirmation GUI supporting both `Vault` money and `PlayerPoints` simultaneously — eliminating drop-trading scams.
   - **`PlayerAuctions`** (`/ah`): Global GUI auction house; enable a `5%–10%` listing/sales tax as an inflation sink.
   - **`QuickShop-Hikari`**: Physical chest shops inside player towns; set `tax: 0.05` and enable `GriefPrevention` integration so shops can only be created inside the owner's claim.
3. **Reward Sinks (`ExcellentCrates` + `nightcore`)**:
   - Place physical crate blocks at your Survival Hub or PvP lobby and use virtual keys (`virtual: true`) so keys cannot be duplicated via chunk/hopper exploits.

---

## 5. RPG Progression, Gameplay QoL & Proximity Voice Chat

- **`AuraSkills`**:
  - Adds RPG skill trees (`Farming`, `Foraging`, `Mining`, `Fighting`, `Archery`) and mana abilities.
  - *HUD Tip*: Set `action_bar.idle: false` in `plugins/AuraSkills/config.yml` so permanent HP/Mana numbers do not constantly overwrite PvP Combat-Tag or navigation action-bar alerts!
- **`Veinminer` (`veinminer-paper` + `veinminer-enchant`)**:
  - Instead of letting every wooden pickaxe vein-mine entire caves on day 1, pair `veinminer-paper` with `veinminer-enchant` so players must enchant their pickaxe/axe with the **VeinMiner** enchantment, consuming hunger and tool durability per broken block.
- **`GSit`**:
  - Enables `/sit`, `/lay`, `/crawl`, and right-clicking stairs/slabs with an empty hand. Disable `/sit` inside `arena` via WorldGuard `blocked-cmds` so players cannot abuse sitting hitboxes during PvP!
- **`Simple Voice Chat` (`voicechat-bukkit`) + `Geyser-Spigot` UDP Port Planning**:
  - Both `Geyser` (default `19132/UDP`) and `Simple Voice Chat` (default `24454/UDP`) require **dedicated open UDP ports** on your hosting panel or VPS firewall.
  - Ask your hosting panel to allocate an extra UDP port, assign one to `Geyser-Spigot/config.yml` (`bedrock.port`) and the other to `voicechat/voicechat-server.properties` (`port=`), and configure `Floodgate` (`key.pem`) so Bedrock players join without needing a paid Java account.

---

## 6. Menus, NPCs, Holograms, Chat Formatting & Scripting

1. **Interactive Hub NPCs & Holograms (`FancyNpcs` / `Citizens` + `FancyHolograms`)**:
   - **`FancyNpcs`** & **`FancyHolograms`** use modern Minecraft Display Entities (`TextDisplay`, `Interaction`) — zero ticking entity AI overhead and super crisp floating text!
   - Keep **`Citizens`** when you need pathfinding NPCs, guards, or plugins that specifically hook the `Citizens` API.
2. **Central Hub GUI (`DeluxeMenus`)**:
   - Bind `/smp` or `/help` to a clean 27-slot or 45-slot `DeluxeMenus` inventory connecting `/rtp`, `/ah`, `/jobs browse`, `/reward`, `/homes`, and `/crates` in one click (see `examples/server-configs/DeluxeMenus/main_menu.yml`).
3. **Chat & Tablist (`LPC` + `TAB` + `InfiniteAnnouncements`)**:
   - **`LPC`** formats chat automatically using LuckPerms prefixes (`{prefix}{name} &8» &f{message}`).
   - **`TAB`** manages the compact right-side Scoreboard (`display-condition: '%world%!=lobby'`) and sorted Tablist.
   - **`InfiniteAnnouncements`** broadcasts periodic tips; disable announcements in `lobby` so waiting/unauthenticated players see a spotless screen.
4. **Custom Mechanics (`Skript` + `SkBee` + Paper Native Dialog Plugin)**:
   - Use **`Skript` + `SkBee`** for rapid gameplay loops (combat-tag rules, custom crafting recipes, event timers) using strict 4-space indentation and UUID-keyed variables (`{var::%uuid of player%}`).
   - Use a lightweight **Paper Native Dialog Plugin** (`1.21.6+` / `26.3`) for pre-auth Mobile/Desktop routing, graphical authentication, and Waiting Lobby HUD isolation.

---

## 7. Skins, Entity Cleanup, Profiling & Safe Maintenance

- **`SkinsRestorer`**: Essential when running `online-mode=false` (with `AuthMe`) so Java players see their real Mojang skins and `/skin <name>` works seamlessly.
- **`LetMeDespawn` + `ClearLag`**:
  - Vanilla zombies/skeletons that pick up dropped dirt or rotten flesh stop despawning naturally and slowly eat up your mob cap. **`LetMeDespawn`** makes mobs drop picked-up items and despawn normally while leaving named/tamed mobs untouched.
  - In **`ClearLag`**, **never** wipe boats, minecarts, item frames, villagers, or named armor stands during timed sweeps — only clear common unstacked ground trash (`cobblestone`, `rotten_flesh`, `dirt`, `arrows`) and rely on `spigot.yml` `merge-radius` first.
- **`spark`**:
  - Built into modern Paper or installed in `plugins/`: run `/spark profiler start --timeout 60` during peak hours to pinpoint any laggy Skript loop, chunk hopper chain, or plugin listener down to the exact millisecond.
- **`AutoUpdatePlugins`**:
  - Schedule plugin updates **only during off-peak maintenance windows** onto a backup/staging copy first, rather than auto-overwriting core jars (`AuthMe`, `LuckPerms`, `Multiverse-Core`, `TAB`) mid-season without checking breaking config migrations.
