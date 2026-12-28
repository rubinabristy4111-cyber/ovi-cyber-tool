[app]

title = OVI Cyber Tool
package.name = ovicybertool
package.domain = org.ovicyber

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = INTERNET, ACCESS_NETWORK_STATE

android.api = 33
android.minapi = 23
android.ndk = 25b
android.accept_sdk_license = True

android.skip_update = True

[buildozer]

log_level = 2
warn_on_root = 1
