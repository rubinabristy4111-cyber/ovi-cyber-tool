
[app]

title = OVI Cyber Tool PRO
package.name = ovicybertool
package.domain = org.ovi

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf

version = 1.0

requirements = python3==3.12.10,kivy,requests

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,ACCESS_NETWORK_STATE

android.api = 33
android.minapi = 21
android.ndk = 28c

android.archs = arm64-v8a,armeabi-v7a

android.accept_sdk_license = True
android.allow_backup = True
android.skip_update = True

p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1
