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
