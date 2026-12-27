package com.examplesmp.starterdialog;

import io.papermc.paper.dialog.Dialog;
import io.papermc.paper.registry.data.dialog.ActionButton;
import io.papermc.paper.registry.data.dialog.DialogBase;
import io.papermc.paper.registry.data.dialog.action.DialogAction;
import io.papermc.paper.registry.data.dialog.body.DialogBody;
import io.papermc.paper.registry.data.dialog.type.DialogType;
import java.time.Duration;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.event.ClickCallback;
import net.kyori.adventure.text.format.TextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.World;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.player.PlayerQuitEvent;
import org.bukkit.event.player.PlayerResourcePackStatusEvent;
import org.bukkit.plugin.java.JavaPlugin;

/**
 * Minimal, clean reference implementation demonstrating:
 *  1) Client-font-safe Component builder (never forces minecraft:default font, bold = false).
 *  2) Waiting for Resource Pack load before opening Paper Native Dialogs.
 *  3) Mobile vs Desktop UI mode selection using native ActionButtons.
 */
public final class StarterDialogPlugin extends JavaPlugin implements Listener {

    private final Map<UUID, String> selectedDevice = new HashMap<>();

    @Override
    public void onEnable() {
        saveDefaultConfig();
        Bukkit.getPluginManager().registerEvents(this, this);
        if (getCommand("modes") != null) {
            getCommand("modes").setExecutor(this);
        }
    }

    /**
     * Leave .font(...) unset and bold=false so the player's own client pixel font pack renders cleanly!
     */
    private static Component cleanLabel(String text, int hexColor) {
        return Component.text(text)
                .color(TextColor.color(hexColor))
                .decoration(TextDecoration.BOLD, false)
                .decoration(TextDecoration.ITALIC, false);
    }

    private static ClickCallback.Options singleUseOpts() {
        return ClickCallback.Options.builder()
                .uses(1)
                .lifetime(Duration.ofHours(2))
                .build();
    }

    @EventHandler
    public void onPackStatus(PlayerResourcePackStatusEvent event) {
        if (event.getStatus() == PlayerResourcePackStatusEvent.Status.SUCCESSFULLY_LOADED) {
            Player player = event.getPlayer();
            Bukkit.getScheduler().runTaskLater(this, () -> {
                if (player.isOnline()) {
                    openDevicePicker(player);
                }
            }, 12L);
        }
    }

    @EventHandler
    public void onQuit(PlayerQuitEvent event) {
        selectedDevice.remove(event.getPlayer().getUniqueId());
    }

    public void openDevicePicker(Player player) {
        ActionButton mobileBtn = ActionButton.builder(cleanLabel("Mobile Launcher  •  Compact Touch Buttons", 0x4ade80))
                .width(240)
                .action(DialogAction.customClick((view, aud) -> {
                    if (aud instanceof Player p && p.isOnline()) {
                        Bukkit.getScheduler().runTask(this, () -> {
                            selectedDevice.put(p.getUniqueId(), "mobile");
                            openModeSelector(p);
                        });
                    }
                }, singleUseOpts()))
                .build();

        ActionButton desktopBtn = ActionButton.builder(cleanLabel("Desktop PC  •  Full Graphical Layout", 0x7dd3fc))
                .width(240)
                .action(DialogAction.customClick((view, aud) -> {
                    if (aud instanceof Player p && p.isOnline()) {
                        Bukkit.getScheduler().runTask(this, () -> {
                            selectedDevice.put(p.getUniqueId(), "desktop");
                            openModeSelector(p);
                        });
                    }
                }, singleUseOpts()))
                .build();

        DialogBase base = DialogBase.builder(cleanLabel("Select Your Device", 0x4ade80))
                .canCloseWithEscape(true)
                .pause(false)
                .body(List.of(DialogBody.plainMessage(
                        cleanLabel("Choose your device type for the smoothest interface experience:", 0xe5e7eb), 320)))
                .build();

        player.showDialog(Dialog.create(f -> f.empty()
                .base(base)
                .type(DialogType.multiAction(List.of(mobileBtn, desktopBtn), null, 1))));
    }

    public void openModeSelector(Player player) {
        int online = Bukkit.getOnlinePlayers().size();
        int ping = Math.max(0, player.getPing());

        ActionButton survivalBtn = ActionButton.builder(cleanLabel("Survival SMP", 0x4ade80))
                .width(230)
                .action(DialogAction.customClick((view, aud) -> {
                    if (aud instanceof Player p && p.isOnline()) {
                        Bukkit.getScheduler().runTask(this, () -> teleportToConfiguredWorld(p, "worlds.survival", "world"));
                    }
                }, singleUseOpts()))
                .build();

        ActionButton arenaBtn = ActionButton.builder(cleanLabel("PvP Arena", 0xfbbf24))
                .width(230)
                .action(DialogAction.customClick((view, aud) -> {
                    if (aud instanceof Player p && p.isOnline()) {
                        Bukkit.getScheduler().runTask(this, () -> teleportToConfiguredWorld(p, "worlds.arena", "arena"));
                    }
                }, singleUseOpts()))
                .build();

        ActionButton closeBtn = ActionButton.builder(cleanLabel("Close", 0xffffff))
                .width(140)
                .action(DialogAction.customClick((view, aud) -> {
                    if (aud instanceof Player p) Bukkit.getScheduler().runTask(this, p::closeDialog);
                }, singleUseOpts()))
                .build();

        Component statusLine = cleanLabel("Online: " + online + "  •  Ping: " + ping + "ms", 0x9ca3af);
        DialogBase base = DialogBase.builder(cleanLabel("ExampleSMP  •  Select Mode", 0x4ade80))
                .canCloseWithEscape(true)
                .pause(false)
                .body(List.of(DialogBody.plainMessage(statusLine, 320)))
                .build();

        player.showDialog(Dialog.create(f -> f.empty()
                .base(base)
                .type(DialogType.multiAction(List.of(survivalBtn, arenaBtn), closeBtn, 1))));
    }

    private void teleportToConfiguredWorld(Player player, String cfgPath, String fallbackName) {
        String worldName = getConfig().getString(cfgPath, fallbackName);
        World target = Bukkit.getWorld(worldName);
        player.closeDialog();
        if (target != null) {
            Location spawn = target.getSpawnLocation();
            player.teleport(spawn);
        }
    }

    @Override
    public boolean onCommand(CommandSender sender, Command command, String label, String[] args) {
        if (sender instanceof Player player) {
            if (!selectedDevice.containsKey(player.getUniqueId())) {
                openDevicePicker(player);
            } else {
                openModeSelector(player);
            }
        }
        return true;
    }
}
