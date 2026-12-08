# CariClient

Client-side Fabric mod project for Minecraft 1.21.11.

## Build
Requires JDK 21 and Gradle 9.7.1.

```bash
gradle build
```

The built JAR is placed in `build/libs/`.

## Current starter features
- Right Shift opens a basic ClickGUI.
- Module buttons have enabled/disabled states.
- Fabric keybinding is registered through the Controls menu.

## Important
This is the initial project foundation, not the finished feature set. The module buttons currently store their toggle state only in memory. Search, persistent configs, per-module keybind editing, and the actual SeeInvisible rendering implementation still need to be added and tested.
