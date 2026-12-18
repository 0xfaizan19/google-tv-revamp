#!/bin/zsh
# Print the TV's on-screen elements (text, description, id, bounds). Focused element marked with *.
# Usage: export ANDROID_SERIAL=<tv-ip>:<port>; ./ui.sh
adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1
adb shell cat /sdcard/ui.xml | python3 -c '
import sys,xml.etree.ElementTree as E
for n in E.fromstring(sys.stdin.read()).iter("node"):
  a=n.attrib; t=a.get("text",""); d=a.get("content-desc","")
  if t or d or a.get("focused")=="true":
    print(("*" if a.get("focused")=="true" else " "), repr(t)[:60], repr(d)[:50], a.get("resource-id","").split("/")[-1], a.get("bounds"))'
