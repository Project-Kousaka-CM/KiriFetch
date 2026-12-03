# KiriFetch

KiriFetch is an offline Android system information utility built with Java and
native Android controls. It targets API 19, supports API 14+, and uses locally
bundled artwork. The device and ROM choose the native UI skin through
`Theme.DeviceDefault`; Kousaka orange is reserved for app-specific accents. It
reads public Android system information and does not need network access or
permissions.

## Build

The workspace SDK and build toolchain are documented in [TOOLCHAIN.md](TOOLCHAIN.md).
Build the normal debug APK with:

```sh
./gradlew assembleDebug
```

To test Android-version character selection on a Project Kousaka build, bypass
Kousaka property detection in the debug APK with:

```sh
./gradlew assembleDebug -Pkirifetch.disableKousakaDetection=true
```

The switch affects only debug builds. Release builds always perform normal
Project Kousaka detection. The default debug build also performs detection.
