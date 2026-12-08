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
