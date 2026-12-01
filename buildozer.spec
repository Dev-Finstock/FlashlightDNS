[app]
title = FlashlightDNS
package.name = flashlightdns
package.domain = org.lasersoftware

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf

version = 1.0.0

requirements = python3,kivy==2.3.0

icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/titles.png

orientation = portrait
fullscreen = 0

android.permissions = INTERNET, ACCESS_NETWORK_STATE, ACCESS_WIFI_STATE

android.api = 34
android.minapi = 24
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
