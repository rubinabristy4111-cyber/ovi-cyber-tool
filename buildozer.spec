[app]

# অ্যাপের নাম ও প্যাকেজ তথ্য
title = OVI Cyber Tool PRO
package.name = ovicybertool
package.domain = org.ovi

# সোর্স কোড সেটিংস
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf

# ভার্সন
version = 1.0

# প্রয়োজনীয় লাইব্রেরি (ভার্সন কনফ্লিক্ট ছাড়া)
requirements = python3,kivy==2.3.0,requests

# স্ক্রিন ওরিয়েন্টেশন ও ফুলস্ক্রিন
orientation = portrait
fullscreen = 0

# ইন্টারনেট ও অন্যান্য পারমিশন
android.permissions = INTERNET,ACCESS_NETWORK_STATE

# স্ট্যাবল Android SDK ও Build Tools (Aidl এরর সমাধানের জন্য)
android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools = 33.0.2
android.accept_sdk_license = True

# আর্কিটেকচার (সব নতুন ও পুরনো ফোনের জন্য)
android.archs = arm64-v8a,armeabi-v7a

# ব্যাকআপ অনুমতি
android.allow_backup = True

[buildozer]

# লগ লেভেল (২ মানে বিস্তারিত লগ)
log_level = 2

# রুট ইউজার ওয়ার্নিং বন্ধ রাখা
warn_on_root = 1
