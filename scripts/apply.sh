#!/bin/zsh
# Speed, declutter and Home-override commands used in the revamp.
# Usage: export ANDROID_SERIAL=<tv-ip>:<connect-port>; ./apply.sh
set -e
: ${ANDROID_SERIAL:?Set ANDROID_SERIAL to <tv-ip>:<connect-port>}

# Menus 2x faster
for k in window_animation_scale transition_animation_scale animator_duration_scale; do
  adb shell settings put global $k 0.5
done

# Turn off apps you don't use (reversible: adb shell pm enable <package>)
adb shell pm disable-user --user 0 com.tcl.browser

# Projectivy Launcher must be installed from the Play Store first:
#   adb shell am start -a android.intent.action.VIEW -d "market://details?id=com.spocky.projengmenu"
# Then let Projectivy catch the Home button (Google TV ignores the normal default-home setting):
SVC=com.spocky.projengmenu/com.spocky.projengmenu.services.ProjectivyAccessibilityService
CUR=$(adb shell settings get secure enabled_accessibility_services | tr -d '\r')
if [[ -z "$CUR" || "$CUR" == null ]]; then NEW=$SVC; else NEW="$CUR:$SVC"; fi
adb shell settings put secure enabled_accessibility_services "$NEW"
adb shell settings put secure accessibility_enabled 1
echo "Done. Press Home on the TV to check."
