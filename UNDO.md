# Undo guide

Run the commands with adb connected to the TV (`export ANDROID_SERIAL=<tv-ip>:<connect-port>`).

## adb changes

| Change | Undo |
|---|---|
| Menu animations 0.5× (were 1×) | `adb shell settings put global window_animation_scale 1.0`<br>`adb shell settings put global transition_animation_scale 1.0`<br>`adb shell settings delete global animator_duration_scale` |
| TCL browser turned off | `adb shell pm enable com.tcl.browser` |
| Projectivy Launcher installed | Settings → Apps → Projectivy Launcher → Uninstall, or `adb shell pm uninstall com.spocky.projengmenu` |
| Projectivy Home-button override | Settings → System → Accessibility → Projectivy → off, or `adb shell settings put secure enabled_accessibility_services ""` |
| Home role set to Projectivy | `adb shell cmd role add-role-holder android.app.role.HOME com.google.android.apps.tv.launcherx` |

Any other app turned off with `pm disable-user` comes back with `adb shell pm enable <package>`, or on the TV: Settings → Apps → See all apps → Show system apps → the app → Enable.

## Projectivy changes (made in its own menus)

| Change | Undo |
|---|---|
| Apps hidden from TV Apps | Long-press TV Apps in the side menu → Advanced settings → Manage apps → switch back on |
| Mobile Apps row hidden | Menu → Edit categories → Mobile Apps → Visible on |
| Wallpaper category Landscapes → Night | Settings → Appearance → Wallpaper → Configure → Category |
| Wallpaper brightness 0 → −25 | Settings → Appearance → Wallpaper → Picture adjustment → Brightness |

## Tried and reverted

| Change | Result |
|---|---|
| `wm size 3840x2160` + `wm density 640` for 4K menus | Size is locked at 1080p by firmware, so density alone blew up the menus. Reverted with `adb shell wm density reset` and `adb shell wm size reset`. |
