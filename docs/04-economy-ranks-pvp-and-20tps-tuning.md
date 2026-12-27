# Chapter 4: Inflation-Resistant Economy, Ranks, PvP & 20.0 TPS Tuning

Long-term SMP retention relies on three pillars: **a clean HUD that respects mobile touch controls**, **a balanced economy with real money sinks**, and **rock-solid 20.0 TPS performance**.

---

## 1. Compact Mobile-Friendly Scoreboard Design (DonutSMP-Inspired)

On mobile devices, touch controls (D-pad, Jump, Attack, Hotbar) occupy ~35% of the left and right edges of the screen. Wide Scoreboards with long strikethrough dividers (`&m--------------------`) overlap touch buttons and frustrate mobile players.

- **Keep it compact**: Limit the sidebar to **7–9 essential lines** (`Player`, `Rank`, `Balance`, `K/D`, `Ping`).
- **Avoid exotic fallback Unicode**: Stick to clean ASCII symbols or custom pixel badges defined in `assets/minecraft/font/default.json` (Private Use Area `\uE000..\uE1FF`) for uniform rendering across PC and mobile.

---

## 2. Economy Sinks & Exploit Prevention

Without consistent money sinks, AFK farms cause hyperinflation within weeks:
- **Dynamic Market / Auction Tax (5% – 10%)**: Apply a small percentage tax on shop sales and player auction listings (`QuickShop-Hikari` / `PlayerAuctions`).
- **Progression Sinks**: Tie rank upgrades, skill progression, vault slots, or gear crafting to in-game currency costs.
- **Strict Input Validation**: Every custom pay/buy/sell command must validate `amount > 0`, `!Double.isNaN(amount)`, and `balance >= cost` before mutating balances.

---

## 3. Fair PvP Combat-Tag (15-Second Anti-Escape)

Prevent players from escaping losing fights via `/spawn`, `/rtp`, `/home`, or `/menu`:
- Record `System.currentTimeMillis()` on both attacker and victim during `EntityDamageByEntityEvent`.
- Block all teleportation and mode-switching commands for **15 seconds** after the last hit.
- Penalize combat-logging (`PlayerQuitEvent` while tagged) with instant elimination so gear drops fairly.

---

## 4. `Paper` / `LeafMC` 20.0 TPS Optimization Checklist

1. **Pre-generate worlds before launch** with `Chunky`:
   ```text
   /chunky world world
   /chunky radius 5000
   /chunky start
   ```
   *(Pre-generation eliminates ~70% of CPU spikes when dozens of players run `/rtp` simultaneously).*
2. **`server.properties`**:
   - `view-distance=7` (or `8`)
   - `simulation-distance=5`
   - `network-compression-threshold=256`
3. **`spigot.yml`**:
   - Tune `entity-activation-range` (`animals: 16`, `monsters: 24`, `misc: 8`) and `merge-radius` (`item: 3.5`, `exp: 4.0`) to batch ground items naturally instead of wiping rare player drops with aggressive clear timers.
4. **JVM Flags (Java 21 / GraalVM 25)**:
   - Match `-Xms` and `-Xmx` (e.g. `-Xms6G -Xmx6G`) with **Aikar's Flags** or **MeowIce G1GC Flags**, always reserving `1.5GB – 2GB` of host RAM for the OS/container so the Linux OOM-Killer never terminates your server process.
