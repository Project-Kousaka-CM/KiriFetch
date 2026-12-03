# Build toolchain

The project pins Gradle 8.2 with the Gradle Wrapper and Android Gradle Plugin
8.2.2. It uses Java 17 or newer, compile SDK 34, minimum SDK 14, target SDK 19,
and Android Build Tools 34.0.0. The SDK is installed in `.toolchain/android-sdk`
in this workspace and is not part of source control.

For a fresh Linux checkout, install Android SDK Command-line Tools and then run:

```sh
sdkmanager 'platforms;android-34' 'build-tools;34.0.0' 'platform-tools'
yes | sdkmanager --licenses
./gradlew assembleDebug
```

Set `ANDROID_SDK_ROOT` if the SDK is not at the platform's default location.
The launcher script may also be run with `ANDROID_HOME` set. Android 19 is
included in the local workspace for legacy device and emulator checks, but the
current source compiles against API 34 to use the current Android Gradle Plugin.
