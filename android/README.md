# Game Day Tracker for Android

This debug-installable app opens the sports tracker from `tracker-examples/index.html` and keeps the page, styles, and script inside the APK so it runs offline.

The packaged copy is the current tracker page. Google Fonts links are replaced with the bundled font files in `app/src/main/assets/fonts` so the same typefaces still load with no network. Scores stay on the Dec 29–30 snapshot. The app does not add live odds.

## Build

```bash
cd android
./gradlew assembleDebug
```

The APK is written to `app/build/outputs/apk/debug/app-debug.apk`. App name: Game Day Tracker.

`sync_assets.py` copies the current tracker and original hub pages into the app assets before each build. The original hub file in the repository is left unchanged.
