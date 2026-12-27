# Chapter 2: Paper Native Dialog UI (`1.21.6+` / `26.3`) for Mobile & Desktop

Starting in **Minecraft Java 1.21.6+ through 26.3**, PaperMC exposes the official `io.papermc.paper.dialog.Dialog` API, enabling server-driven text inputs (`TextDialogInput`), buttons (`ActionButton`), and rich graphical bodies (`PlainMessageDialogBody`) with zero client mods.

However, modern SMP communities include both **Desktop PC players** and **Mobile Java Launcher players (Zalith Launcher, Horizon, PojavLauncher, FoldCraft)**. Forcing a single heavy bitmap-overlay dialog onto small mobile touchscreens causes touch-hitbox misses and keyboard clipping.

---

## 1. Pre-Authentication Device Routing (Mobile vs. Desktop)

Right after `PlayerResourcePackStatusEvent.Status.SUCCESSFULLY_LOADED` fires, open a lightweight **Device Picker** using pure native `ActionButton` widgets *before* showing Login or Registration:

- **Mobile Flow (Touch-First, Frameless UI)**:
  - **Omit tall background book/frame bitmaps** from Login and Registration dialogs so the Android on-screen IME keyboard never pushes input fields off-screen.
  - Build the Game Mode Selector exclusively out of native `ActionButton` controls (`DialogType.multiAction`) — single-tap reliable on every touchscreen with zero `ClickEvent` glyph misalignment.
- **Desktop Flow (Graphical Custom-Font UI)**:
  - Render 2-page open book frames (inspired by **NewGen** RPG servers) and 3D banner cards (inspired by **Hoplite**) inside `PlainMessageDialogBody`.
  - Always include a **real native `ActionButton` at the bottom** allowing players to switch back to the Mobile UI in one click if they selected Desktop by mistake.

---

## 2. Three Golden Rules for Zero Clipping & Crisp Client Fonts

### Rule 1: Keep `ascent <= 8` on Every Dialog Font Bitmap
Inside Minecraft's `DialogScreen`, body widgets are placed inside a `ScrollableLayout` whose OpenGL scissor box (`glScissor`) starts right at the top of line 1 (`y = 33` GUI px below the header).
- Vanilla text lines have a baseline `8` GUI px below the top of the line.
- Any bitmap glyph in `font/ui.json` with `"ascent" > 8` extends above `y = 33` and gets **sliced off at the top**!
- **Fix**: Always declare `"ascent": 8` (or `<= 8`) so the entire `height` of your UI sprite renders downward from the top of line 1.

### Rule 2: Never Force `.font("minecraft:default")` or `BOLD` on Button Labels
Many players use custom pixel-font Resource Packs (especially for accented languages such as Vietnamese).
- Explicitly serializing `.font(Key.key("minecraft:default"))` and `TextDecoration.BOLD = true` onto `ActionButton` labels overrides client font hooks and duplicates pixel columns by `+1px`, smearing delicate 1px pixel-art diacritics.
- **Fix**: Apply `.font(customUiFontKey)` *only* to leaf sprite components (`\uE200...`). Leave `.font(...)` unset (`null`) and set `TextDecoration.BOLD = false` on all button labels and text inputs.

### Rule 3: Safe Mobile `Back`-Button Recovery (Without Resetting Password Typing)
On Android launchers, pressing the physical/gesture `Back` key can occasionally dismiss a dialog in the Waiting Lobby.
- **Never** blindly re-call `player.showDialog(...)` on a 1-second timer — doing so wipes out whatever password the player is actively typing!
- **Fix**: Only trigger dialog recovery upon gameplay events that **cannot fire while a GUI screen is open** (`PlayerAnimationEvent` arm swing on screen tap, `PlayerInteractEvent`, or `PlayerMoveEvent` camera rotation `> 3.5°`) guarded by a `1.5s` debounce cooldown.
