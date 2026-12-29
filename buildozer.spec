[app]

# অ্যাপের নাম
title = OVI Cyber Tool PRO

# প্যাকেজের নাম ও ডোমেইন
package.name = ovicybertool
package.domain = org.ovicyber

# সোর্স কোডের ফোল্ডার
source.dir = .

# কোন ফাইলগুলো APK-তে যুক্ত হবে (py, png, jpg, kv, atlas, এবং ttf ফন্ট)
source.include_exts = py,png,jpg,kv,atlas,ttf

# অ্যাপের ভার্সন
version = 0.1

# প্রয়োজনীয় লাইব্রেরি (Python 3.11 সাপোর্টেড)
requirements = python3==3.11.9,hostpython3==3.11.9,kivy==2.3.0


# স্ক্রিন ওরিয়েন্টেশন
orientation = portrait

# ফুলস্ক্রিন বন্ধ রাখা (স্ট্যাটাস বার দেখা যাবে)
fullscreen = 0

# প্রয়োজনীয় অ্যান্ড্রয়েড পারমিশন
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE

# অ্যান্ড্রয়েড API লেভেল
android.api = 33
android.minapi = 21
android.ndk = 25b

# আর্কিটেকচার (বেশিরভাগ ফোনের জন্য)
android.archs = arm64-v8a, armeabi-v7a

# গুগল প্লে স্টোর বা নতুন অ্যান্ড্রয়েডের জন্য ব্যাকআপ অনুমোদন
android.allow_backup = True

# লাইসেন্স স্বয়ংক্রিয়ভাবে গ্রহণ করা
android.accept_sdk_license = True

[buildozer]

# লগ লেভেল (2 মানে বিস্তারিত এরর দেখাবে)
log_level = 2

# রুট ইউজার হিসেবে চালানোর ওয়ার্নিং বন্ধ রাখা
warn_on_root = 0
