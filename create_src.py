
from pathlib import Path

FILES = {
    "src/main/java/dev/cari/client/CariClient.java": r'''
package dev.cari.client;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.minecraft.client.KeyMapping;
import com.mojang.blaze3d.platform.InputConstants;
import org.lwjgl.glfw.GLFW;

public class CariClient implements ClientModInitializer {
    public static KeyMapping menuKey;

    @Override
    public void onInitializeClient() {
        menuKey = KeyBindingHelper.registerKeyBinding(
            new KeyMapping(
                "key.cariclient.menu",
                InputConstants.Type.KEYSYM,
                GLFW.GLFW_KEY_RIGHT_SHIFT,
                "category.cariclient"
            )
        );

        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            while (menuKey.consumeClick()) {
                if (client.screen == null) {
                    client.setScreen(new CariClickGui());
                }
            }

            ModuleManager.tick(client);
        });
    }
}
''',

    "src/main/java/dev/cari/client/CariModule.java": r'''
package dev.cari.client;

public class CariModule {
    private final String name;
    private final String category;
    private boolean enabled;

    public CariModule(String name, String category) {
        this.name = name;
        this.category = category;
        this.enabled = false;
    }

    public String getName() {
        return name;
    }

    public String getCategory() {
        return category;
    }

    public boolean isEnabled() {
        return enabled;
    }

    public void toggle() {
        enabled = !enabled;
    }

    public void setEnabled(boolean value) {
        enabled = value;
    }
}
''',

    "src/main/java/dev/cari/client/ModuleManager.java": r'''
package dev.cari.client;

import net.minecraft.client.Minecraft;
import java.util.ArrayList;
import java.util.List;

public class ModuleManager {
    public static final List<CariModule> MODULES = new ArrayList<>();

    static {
        MODULES.add(new CariModule("SeeInvisible", "Render"));
        MODULES.add(new CariModule("Fullbright", "Render"));
        MODULES.add(new CariModule("FPS Display", "HUD"));
        MODULES.add(new CariModule("Coordinates", "HUD"));
        MODULES.add(new CariModule("Sprint", "Movement"));
    }

    public static void tick(Minecraft client) {
        // Module update loop
    }
}
''',

    "src/main/java/dev/cari/client/CariClickGui.java": r'''
package dev.cari.client;

import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;

public class CariClickGui extends Screen {

    public CariClickGui() {
        super(Component.literal("CariClient"));
    }

    @Override
    protected void init() {
        int left = width / 2 - 120;
        int top = height / 2 - 110;

        int i = 0;
        for (CariModule module : ModuleManager.MODULES) {
            addRenderableWidget(Button.builder(
                label(module),
                button -> {
                    module.toggle();
                    button.setMessage(label(module));
                }
            ).bounds(left + 15, top + 45 + i * 35, 210, 28).build());
            i++;
        }

        addRenderableWidget(Button.builder(
            Component.literal("Close"),
            button -> onClose()
        ).bounds(left + 15, top + 230, 210, 28).build());
    }

    private Component label(CariModule module) {
        return Component.literal(
            (module.isEnabled() ? "§aON  " : "§cOFF ")
            + module.getName()
        );
    }

    @Override
    public void render(
        GuiGraphics graphics,
        int mouseX,
        int mouseY,
        float delta
    ) {
        renderBackground(graphics, mouseX, mouseY, delta);

        int left = width / 2 - 120;
        int top = height / 2 - 110;

        graphics.fill(left, top, left + 240, top + 275, 0xEE15151D);
        graphics.fill(left, top, left + 240, top + 3, 0xFFE04455);

        graphics.drawCenteredString(
            font, "CARI CLIENT",
            width / 2, top + 18, 0xFFFFFFFF
        );

        super.render(graphics, mouseX, mouseY, delta);
    }

    @Override
    public boolean isPauseScreen() {
        return false;
    }
}
''',

    "src/main/resources/fabric.mod.json": r'''
{
  "schemaVersion": 1,
  "id": "cariclient",
  "version": "0.1.0",
  "name": "CariClient",
  "description": "CariClient Fabric client",
  "environment": "client",
  "entrypoints": {
    "client": [
      "dev.cari.client.CariClient"
    ]
  },
  "depends": {
    "fabricloader": ">=0.19.5",
    "minecraft": "1.21.11",
    "java": ">=21",
    "fabric-api": "*"
  }
}
''',

    "src/main/resources/assets/cariclient/lang/en_us.json": r'''
{
  "key.cariclient.menu": "Open CariClient menu",
  "category.cariclient": "CariClient"
}
'''
}

for filename, content in FILES.items():
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")
    print("Created:", filename)

print("CariClient src files created!")
