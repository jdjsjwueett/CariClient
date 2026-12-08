
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent

FILES = {
    "settings.gradle": """
pluginManagement {
    repositories {
        maven { url = 'https://maven.fabricmc.net/' }
        gradlePluginPortal()
        mavenCentral()
    }
}
rootProject.name = 'CariClient'
""",

    "build.gradle": """
plugins {
    id 'net.fabricmc.fabric-loom-remap' version '1.18-SNAPSHOT'
    id 'maven-publish'
}

version = project.mod_version
group = project.maven_group

base {
    archivesName = project.archives_base_name
}

repositories {
    mavenCentral()
}

dependencies {
    minecraft "com.mojang:minecraft:${project.minecraft_version}"
    mappings loom.officialMojangMappings()
    modImplementation "net.fabricmc:fabric-loader:${project.loader_version}"
    modImplementation "net.fabricmc.fabric-api:fabric-api:${project.fabric_api_version}"
}

tasks.withType(JavaCompile).configureEach {
    options.release = 21
}

java {
    toolchain.languageVersion = JavaLanguageVersion.of(21)
    withSourcesJar()
}

processResources {
    inputs.property "version", project.version
    filesMatching("fabric.mod.json") {
        expand "version": project.version
    }
}
""",

    "gradle.properties": """
org.gradle.jvmargs=-Xmx2G
org.gradle.parallel=true

minecraft_version=1.21.11
loader_version=0.19.5
fabric_api_version=0.141.1+1.21.11

mod_version=0.1.0
maven_group=dev.cari
archives_base_name=cariclient
""",

    "src/main/resources/fabric.mod.json": """
{
  "schemaVersion": 1,
  "id": "cariclient",
  "version": "${version}",
  "name": "CariClient",
  "description": "CariClient Fabric client",
  "environment": "client",
  "entrypoints": {
    "client": ["dev.cari.client.CariClient"]
  },
  "depends": {
    "fabricloader": ">=0.19.5",
    "minecraft": "1.21.11",
    "java": ">=21",
    "fabric-api": "*"
  }
}
""",

    "src/main/java/dev/cari/client/CariClient.java": """
package dev.cari.client;

import com.mojang.blaze3d.platform.InputConstants;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.minecraft.client.KeyMapping;
import net.minecraft.resources.ResourceLocation;

public class CariClient implements ClientModInitializer {
    public static KeyMapping menuKey;

    @Override
    public void onInitializeClient() {
        KeyMapping.Category category = KeyMapping.Category.register(
            ResourceLocation.fromNamespaceAndPath("cariclient", "main")
        );

        menuKey = KeyBindingHelper.registerKeyBinding(
            new KeyMapping(
                "key.cariclient.menu",
                InputConstants.Type.KEYSYM,
                InputConstants.KEY_RIGHT_SHIFT,
                category
            )
        );

        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            while (menuKey.consumeClick()) {
                if (client.screen instanceof CariClickGui) {
                    client.setScreen(null);
                } else if (client.screen == null) {
                    client.setScreen(new CariClickGui());
                }
            }

            ModuleManager.tick(client);
        });
    }
}
""",

    "src/main/java/dev/cari/client/CariModule.java": """
package dev.cari.client;

public class CariModule {
    private final String name;
    private final String category;
    private boolean enabled;

    public CariModule(String name, String category) {
        this.name = name;
        this.category = category;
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
""",

    "src/main/java/dev/cari/client/ModuleManager.java": """
package dev.cari.client;

import net.minecraft.client.Minecraft;
import java.util.ArrayList;
import java.util.List;

public class ModuleManager {
    public static final List<CariModule> MODULES = new ArrayList<>();

    static {
        MODULES.add(new CariModule("Fullbright", "Render"));
        MODULES.add(new CariModule("SeeInvisible", "Render"));
        MODULES.add(new CariModule("Player ESP", "Render"));
        MODULES.add(new CariModule("Item ESP", "Render"));
        MODULES.add(new CariModule("Armor Display", "Render"));
        MODULES.add(new CariModule("Held Item", "Render"));
        MODULES.add(new CariModule("FPS Display", "HUD"));
        MODULES.add(new CariModule("Coordinates", "HUD"));
        MODULES.add(new CariModule("Sprint", "Movement"));
    }

    public static void tick(Minecraft client) {
        // Module logic will be implemented in later updates.
    }
}
""",

    "src/main/java/dev/cari/client/CariClickGui.java": """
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
        int left = width / 2 - 125;
        int top = height / 2 - 130;

        int i = 0;
        for (CariModule module : ModuleManager.MODULES) {
            addRenderableWidget(Button.builder(
                label(module),
                button -> {
                    module.toggle();
                    button.setMessage(label(module));
                }
            ).bounds(left + 15, top + 45 + i * 29, 220, 24).build());
            i++;
        }

        addRenderableWidget(Button.builder(
            Component.literal("Close"),
            button -> onClose()
        ).bounds(left + 15, top + 45 + i * 29, 220, 24).build());
    }

    private Component label(CariModule module) {
        return Component.literal(
            (module.isEnabled() ? "ON  " : "OFF ")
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

        int left = width / 2 - 125;
        int top = height / 2 - 130;

        graphics.fill(left, top, left + 250, top + 390, 0xEE15151D);
        graphics.fill(left, top, left + 250, top + 3, 0xFFE04455);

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
""",

    "src/main/resources/assets/cariclient/lang/en_us.json": """
{
  "key.cariclient.menu": "Open CariClient menu",
  "category.cariclient.main": "CariClient"
}
""",

    ".github/workflows/build.yml": """
name: Build CariClient

on:
  workflow_dispatch:
  push:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Install Java 21
        uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: '21'
          cache: gradle

      - name: Grant permission
        run: chmod +x gradlew || true

      - name: Build mod
        run: gradle build

      - name: Upload JAR
        uses: actions/upload-artifact@v4
        with:
          name: CariClient
          path: build/libs/*.jar
"""
}

def main():
    print("Creating CariClient files...")

    for name, content in FILES.items():
        path = ROOT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content.strip() + "\n", encoding="utf-8")
        print("Created:", name)

    print("\nCariClient files created successfully!")
    print("Open GitHub and upload the project files.")

if __name__ == "__main__":
    main()
