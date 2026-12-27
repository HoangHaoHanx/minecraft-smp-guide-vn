# Chapter 1: Multi-World Architecture & Isolated Waiting Lobby

Dropping unauthenticated players straight into your main Survival world (`world`) before their Resource Pack finishes loading causes major UX and security flaws:
- Players take mob or PvP damage while staring at the resource pack loading splash screen.
- On offline-mode / mixed-auth servers, malicious users logging in under another player's username can briefly glimpse that player's secret base coordinates before getting kicked.
- Global chat broadcasts, sidebar Scoreboards, and BossBars clutter the screen right behind the Login dialog.

---

## 1. Multi-World Topology with Multiverse-Core

A clean, low-memory SMP topology isolates entry traffic from gameplay worlds:

| World Name | Generator | Role | Protection Rules |
| :--- | :--- | :--- | :--- |
| `lobby` | `VoidGen` (Empty void) | Resource Pack loading, Authentication & Mode Selection | PvP off, mob spawning off, movement locked, players hidden |
| `world` / `world_nether` / `world_the_end` | Vanilla / Custom | Main Survival SMP cluster | Previous coordinates saved before moving player to `lobby` |
| `arena` | Flat / Schematic | Free-for-all & 1v1 PvP Arena | 15-second Combat-Tag enforced |

### Creating a zero-chunk-overhead Waiting Lobby:
```text
/mv create lobby normal -g VoidGen
/mv modify set monsters false lobby
/mv modify set animals false lobby
/mv modify set pvp false lobby
/mv modify set weather false lobby
```

---

## 2. Saving & Restoring Exact Survival Coordinates

When a player logs out inside `world` at `(x, y, z)` and reconnects later:
1. During `PlayerJoinEvent`, check whether their current world belongs to the Survival cluster (`world`, `world_nether`, `world_the_end`). If so, **persist their exact coordinates to disk first**, then teleport them to `lobby`.
2. In `plugins/AuthMe/config.yml`, set **`SaveQuitLocation: false`**. This prevents AuthMe from snapping the player back into Survival the instant they enter their password, keeping them safely inside `lobby` until they pick a mode in the Mode Selector.
3. Once they select **Survival SMP**, teleport them back to their saved Survival coordinates (or to `world` spawn / `/rtp` for first-time players).

---

## 3. Complete HUD Isolation in the Waiting Lobby (Chat, Scoreboard & BossBar)

Inspired by networks like **Hoplite**, the Waiting Lobby should feel like a clean, distraction-free Title Screen:

1. **Client-Side Blackout Capsule**:
   - Send a hollow `3x4x3` box of `Material.BLACK_CONCRETE` around the waiting anchor using `player.sendBlockChange(...)`. Because no server-side blocks are modified, hundreds of players can share the same coordinate without collision or chunk overhead.
   - Call `player.hidePlayer(plugin, other)` for all players in `lobby`, then restore visibility (`showPlayer`) upon mode entry.
2. **Suppress the Sidebar Scoreboard (`TAB`)**:
   - Add a world condition to `plugins/TAB/config.yml` (or toggle visibility via `TabAPI.getInstance().getScoreboardManager().setScoreboardVisible(tabPlayer, false, false)`):
     ```yaml
     scoreboard:
       enabled: true
       scoreboards:
         main:
           display-condition: '%world%!=lobby'
     ```
3. **Suppress BossBars in the Waiting Lobby**:
   - Ensure periodic BossBar tasks skip players in `lobby`, and temporarily remove waiting players from active `Bukkit.getBossBars()` (`KeyedBossBar`), restoring them once they teleport into a gameplay world.
4. **Silence Global Chat & Broadcast Clutter**:
   - Enable `hideChat: true` in `AuthMe/config.yml`, remove waiting players from `AsyncChatEvent.viewers()`, and filter outbound non-overlay `ClientboundSystemChatPacket` messages (such as automated entity-clear announcements) until the player enters a game mode.
