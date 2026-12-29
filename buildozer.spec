name: Build OVI Android APK

on:
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-22.04

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          sudo apt-get update
          sudo apt-get install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
          python -m pip install --upgrade pip
          pip install buildozer cython

      - name: Ignore Android preview build tools
        run: |
          python - <<'PY'
          import buildozer.targets.android as android
          from pathlib import Path

          p = Path(android.__file__)
          s = p.read_text()

          old = "if not line.strip().startswith('build-tools;'):"
          new = "if not line.strip().startswith('build-tools;') or 'rc' in line.lower() or 'beta' in line.lower():"

          if old not in s:
              raise SystemExit("Could not find Buildozer version filter")

          p.write_text(s.replace(old, new, 1))
          print("Preview build tools filter installed")
          PY

      - name: Build APK
        run: |
          yes | buildozer android debug

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: OVI-Android-APK
          path: bin/*.apk
          if-no-files-found: warn
