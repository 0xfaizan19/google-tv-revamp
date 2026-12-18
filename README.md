# Google TV revamp (TCL QM7K)

A cleaner, ad-free home screen for a TCL QM7K Google TV (Android TV 14), set up from a Mac over wireless ADB. No root, nothing flashed, and every change can be undone.

![The new home screen: dark night wallpaper, Inputs row and TV Apps row in Projectivy Launcher](images/after-home.png)

## What was changed

| Area | Change | How |
|---|---|---|
| Home screen | Projectivy Launcher (ad-free) replaces the Google TV home | Installed from the Play Store, Home button taken over by Projectivy's accessibility service |
| Speed | Menu animations 2× faster | `settings put global *_animation_scale 0.5` |
| Declutter | Unused apps hidden from the home rows; TCL browser turned off | Projectivy → Manage apps; `pm disable-user` |
| Mobile Apps row | Hidden | Projectivy → Edit categories → Visible off |
| Background | Dark wallpapers only (Wikimedia "Night" category), brightness −25 | Projectivy → Appearance → Wallpaper |

Every change and its undo is in [UNDO.md](UNDO.md).

## What I learned

| Finding | Detail |
|---|---|
| 4K menus aren't possible on this TV | The graphics layer is capped by firmware (`ro.surface_flinger.max_graphics_width/height = 1920x1080`). `wm size 3840x2160` is ignored, and `wm density 640` alone makes the menus huge. Video still plays in 4K. |
| Google TV ignores the default Home app | `cmd package set-home-activity` and `cmd role add-role-holder android.app.role.HOME` both succeed, but the Google TV launcher still answers the Home button. |
| What does work | Enabling Projectivy's accessibility service, which catches the Home press. |
| Projectivy's Reorder button | Only responds to a real remote; injected touch taps collapse the side menu first. Do this step by hand. |
| macOS blocked local network access | The app running adb couldn't reach the TV ("No route to host") even after granting Local Network permission. Starting the adb server from Terminal.app fixed it, since Terminal has its own permission. |

## Connecting to the TV

1. On the TV: Settings → System → About → press **Android TV OS build** 7 times to unlock Developer options.
2. Settings → System → Developer options → turn on **Wireless debugging**, allow it on your network, then **Pair device with pairing code**.
3. On the Mac (`brew install --cask android-platform-tools`):

```bash
adb pair <tv-ip>:<pairing-port> <6-digit-code>
```

```bash
adb connect <tv-ip>:<connect-port>
```

```bash
export ANDROID_SERIAL=<tv-ip>:<connect-port>
```

If `adb` can't reach the TV on macOS, start the adb server from Terminal.app first (`adb kill-server; adb start-server`). The connect port changes after a TV restart; find it with:

```bash
dns-sd -B _adb-tls-connect._tcp local.
```

Wireless debugging turns itself off after the TV sleeps or restarts, so switch it back on before each session.

## Files

| Path | What it is |
|---|---|
| [scripts/apply.sh](scripts/apply.sh) | The adb commands for speed, declutter and the Home override |
| [scripts/ui.sh](scripts/ui.sh) | Prints what's on the TV screen (text, ids, bounds) so menus can be driven by script |
| [scripts/projectivy_toggle_apps.py](scripts/projectivy_toggle_apps.py) | Switches apps on/off in Projectivy's Manage apps panel, waiting for the list to settle before each tap |
| [scripts/projectivy_app_states.py](scripts/projectivy_app_states.py) | Reads every switch in that panel |
| [scripts/list_menu_options.py](scripts/list_menu_options.py) | Lists every option in an open Projectivy settings page |
| [checklist/index.html](checklist/index.html) | The on/off checklist used to pick the changes (saving needs the Claude artifact runtime; elsewhere it still works as a local checklist) |

Scripts read the TV from `ANDROID_SERIAL`. Run them with the Projectivy panel already open on screen.

## Lesson

Tapping list switches while a list is still scrolling hits the wrong row. The toggle script waits until two screen reads match before each tap, then re-reads the switch to confirm.
