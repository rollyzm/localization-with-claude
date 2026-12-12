# Flutter localization

The main SKILL.md safety and scope rules take precedence. Target-language ARB examples are in the
locale pack; example: [Turkish](../locales/tr/examples.md).

# ARB resources

If Flutter already uses ARB, e.g. `lib/l10n/app_en.arb`, create or update the target file
`lib/l10n/app_<target>.arb` (e.g. `app_de.arb`). Preserve all keys and translate only values.

For placeholders, preserve metadata:

```json
{
  "welcomeUser": "<target text>, {name}",
  "@welcomeUser": {
    "placeholders": {
      "name": {
        "type": "String"
      }
    }
  }
}
```

Do not delete `@key` metadata.

---

## Flutter locale configuration

Ensure the target locale is supported. Typical configuration:

```dart
supportedLocales: const [
  Locale('en'),
  Locale('<target>'),
],
```

Use the language-only `Locale('<target>')`. Do not invent regional variants; use
`Locale('<target>', '<REGION>')` only when the existing architecture needs country-specific locale
behavior.

---

## Flutter

Look for:

```text
lib/l10n/
lib/localization/
lib/translations/
assets/translations/
assets/lang/
assets/i18n/
```

Look for packages:

```text
flutter_localizations
intl
easy_localization
slang
get
flutter_i18n
```

Look for patterns:

```dart
AppLocalizations.of(context)
.tr
context.tr
Locale(...)
Intl.message(...)
```

Determine the existing localization architecture before adding another one.

Do not introduce a second localization system unnecessarily.

## Runtime and build verification
- Inspect pubspec.yaml, l10n.yaml, delegate setup, generated output path, `MaterialApp`/`CupertinoApp` locale, supportedLocales, localeResolutionCallback, provider/state management, existing packages and actual locale matching. Register required Material/Widgets/Cupertino delegates when architecture requires them. Ensure date picker, time picker, dialogs, built-in validation and platform controls use the target locale; do not add redundant delegates or localization packages.
- Preserve language selection and persistence, system-default option, language/region tag matching (`xx` vs `xx_YY`), fallback behavior, hot switch/restart and app resume. Check context above/below localization provider, dialogs/overlays, router rebuilds, background isolates and remote messages. Avoid stale cached translated strings.
- For ARB read the template locale and metadata, `@@locale`, placeholders and types/format/optionalParameters. Never change generated Dart directly. Run `flutter gen-l10n` only for the project's chosen generation flow and version; inspect untranslated-messages-file if configured. Check actual installed Flutter version and `l10n.yaml` escaping options. Do not force `selectordinal` where generator does not support it.
- Search Text/RichText/TextSpan, buttons, labels, validation, tooltips, semantics, keyboard/action hints, charts, map markers, WebViews, plugin errors, notification channels, accessibility announcements, assets, platform native resources and build flavor-specific strings. Avoid string concatenation and fallback raw exception text.
- Run existing tests; add widget tests for the target and other supported locales, switching, localized form parsing and key screen states. Test 320/360 logical-pixel widths (or supported minima), text scaling, landscape, long names, dark/light and device-native dialogs. Use actual screenshots/golden tests where available; do not overwrite baselines just to make tests pass.
- `flutter analyze`, `flutter test`, generation/build are conditional on installed SDK and safe environment. Inspect project scripts and dependencies; avoid lockfile changes, `pub upgrade`, clean commands or network fetch unless necessary and authorized. See qa-testing.md and native-mobile.md.
