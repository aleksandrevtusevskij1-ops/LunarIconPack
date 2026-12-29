# Lunar Icon Pack

Unofficial Android icon-pack port of the supplied Lunar MTZ icons. Original icon artwork credit belongs to Xenonity; this Android compatibility project is a separate port.

## What changed
- Preserves the 340 supplied PNG icons and their current appfilter mappings.
- Adds common icon-pack discovery intent actions for third-party launchers.
- Adds `tools/generate_fallback_icons.py`: before the APK build, it creates simple, deterministic, colored monogram icons for any `appfilter.xml` entries whose drawable PNG is missing.
- GitHub Actions installs Pillow, runs the fallback generator, builds the debug APK, and uploads it as an artifact.

## Build
Push the project to the `main` branch or manually run **Actions → Build Icon Pack APK**. Download the `Lunar-Icon-Pack-APK` artifact from the successful run.

## Important limits
A standard icon-pack APK cannot automatically discover every app installed on a user's phone and dynamically create icons for all of them inside every launcher. The fallback generator handles app entries present in `appfilter.xml` when their image file is missing. To add an unknown installed app, add its package/activity mapping to `appfilter.xml`; the build then generates a minimalist fallback if its drawable is absent. Launcher support and exact activity matching vary by launcher.
