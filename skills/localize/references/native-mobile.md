# Native mobile, React Native and hybrid

## Android
- Inspect `res/values/strings.xml`, `values-<lang>` (and `values-b+<tag>` for regional/script variants), plurals, arrays, `AndroidManifest.xml` labels, localized shortcuts/widgets, notifications/channel descriptions, permissions rationale, flavor/build variants and SDK-owned text. Respect resource identifiers, `translatable="false"`, formatted flag, XLIFF placeholders, Android positional printf and XML escaping. Do not change manifest permission semantics or application ID.
- Verify system/per-app locale behavior on supported OS versions, app recreation, activity/fragment context, settings persistence, resource fallback, locale config and native dialogs. Do not force language against user preference unless explicitly scoped. Check notifications from background services and deep links. Test Android build/lint using existing toolchain, no SDK/Gradle upgrade.

## iOS
- Inspect `<lang>.lproj/Localizable.strings`, `InfoPlist.strings`, String Catalog `.xcstrings`, `.stringsdict`, storyboard/xib, SwiftUI `Text`, UIKit, extensions/widgets, app intents and permission usage descriptions. Preserve keys, format specifiers, catalog variations, generated assets, bundle IDs and entitlements. Check supported localizations and base fallback. App name may require product approval.
- Test device/app language, date/time pickers, permission dialogs, notifications, lock screen, voiceover, Dynamic Type, landscape and foreground/background. Localize reasons truthfully; never request extra permissions. Inspect release flavor resources and run trusted Xcode tests/build if possible; no signing or deployment changes.

## React Native / hybrid
- Follow frontend.md plus native platform audit. Check JS/native locale synchronization, native modules, Android/iOS resource fallback, Hermes/Intl availability, OTA bundles and WebView text/cookies. Preserve deep links, offline state, keyboard, permissions and platform UI. Validate in both platforms; simulator results don't prove all devices.
