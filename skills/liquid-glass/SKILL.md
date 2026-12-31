---
name: liquid-glass
description: >-
  Add or use the Flutter package `thy_liquid_glass` (published on pub.dev,
  source in ~/Develop/liquid_glass):
  iOS 26 style Liquid Glass widgets with lens distortion, glass ThemeData for
  light and dark, and an Appearance settings sheet (Liquid Glass / Standard,
  Transparency 90–100%, blur), iOS 26 glass buttons through the theme, and
  glass controls (slider, switch, segmented control, floating nav lens).
  Use when a Flutter project asks for liquid glass, glassmorphism,
  frosted/clear glass UI, glass buttons, a glass nav bar, glass bottom
  sheets/dialogs, lens distortion, or the HUMVI-style Appearance settings, or
  when changing the thy_liquid_glass package itself.
---

# Liquid Glass (Flutter package)

Package name: `thy_liquid_glass` (renamed from `liquid_glass`, which on
pub.dev belongs to an unrelated package: never add `liquid_glass` from
pub.dev). License MIT. Published on pub.dev since 0.1.0 (2026-12-31,
<https://pub.dev/packages/thy_liquid_glass>); latest version:
`curl -s https://pub.dev/api/packages/thy_liquid_glass | python3 -c "import sys,json; print(json.load(sys.stdin)['latest']['version'])"`.
Repo <https://github.com/ThyTech/thy_liquid_glass> stays PUBLIC (user's
decision: README images load from raw GitHub URLs and pub.dev links to the
repo; the code is in the pub.dev archive anyway). Tags `v<version>` mark
releases.

This skill lives in the package repo at `.claude/skills/liquid-glass/`;
`~/.claude/skills/liquid-glass` is a symlink to it, so every change to the
skill is a git change in that repo (user: "biar bisa selalu saya kendalikan
perubahan setiap waktu"). Edit the repo copy, never replace the symlink,
and commit/push skill changes only when the user asks.

Package source: `~/Develop/liquid_glass` (the folder keeps its old name).
Example app: `~/Develop/liquid_glass/example` ("Glass Stays", a travel app:
Explore, Saved, Controls, Settings tabs). Read the package `README.md` for
the full API before writing code.

## 1. Check first (Reuse-First)

1. `grep -n liquid_glass pubspec.yaml` in the target project (matches
   `thy_liquid_glass` and the old `liquid_glass` path dependency). If it is
   already a dependency, reuse it; do not add it twice. An old
   `liquid_glass:` path dependency no longer resolves: replace it with
   `thy_liquid_glass` and change the imports (ask first, scope lock).
2. Look for the project's own glass widgets (e.g. `lib/widgets/glass/`).
   If the project already has its own copy (HUMVI does), do NOT replace it
   with the package unless the user asks; scope lock applies.
3. Find the project's brand colors (theme file) to pass to
   `GlassColors.configure`; never invent colors.

## 2. Add the dependency (native CLI only)

Published on pub.dev under MIT (repo `github.com/ThyTech/thy_liquid_glass`
is public):

```sh
flutter pub add thy_liquid_glass
```

Unreleased changes from GitHub (`git: url ... ref: main`), or local,
unpushed package changes with a path dependency:

```sh
flutter pub add 'thy_liquid_glass:{"path":"/Users/thiyan/Develop/liquid_glass"}'
```

Never hand-edit `pubspec.lock`. Never run `dart pub publish` without the
user's explicit go-ahead; a release bumps `version` and adds a CHANGELOG
entry.

## 3. Wire it in `main.dart`

```dart
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  GlassColors.configure(primary: <brand primary>, accent: <bright accent for dark>);
  GlassDevice.isLowEnd = <project's own low-end check, or false>;
  final glass = await GlassAppearanceController.load();
  runApp(MyApp(glass: glass));
}

// In the root widget:
LiquidGlassBuilder(
  appearance: glass,
  builder: (context, appearance) => MaterialApp(
    theme: LiquidGlassTheme.light(appearance),   // or LiquidGlassTheme.apply(existingTheme, appearance: appearance)
    darkTheme: LiquidGlassTheme.dark(appearance),
    ...
  ),
)
```

- Keep the project's state management. The controller is a
  `ValueNotifier<GlassAppearance>`; with Riverpod/Bloc just hold the
  controller in a provider, do not wrap it again.
- If the project already has a ThemeData, use `LiquidGlassTheme.apply`
  instead of replacing its theme.
- Settings entry: `GlassAppearanceSheet.show(context, controller: glass)`.
  Texts follow the locale (`id` / English); pass `strings:` for others.

## 4. Widget cheat sheet

| Need | Use |
| --- | --- |
| Glass card / panel | `LiquidGlass(dark:, blur: GlassAppearanceScope.of(context).blurOn, child:)`, `GlassDecoration`, `ClearGlass` |
| List card | `GlassGroupTile` + `GlassStatusRow` (status color always with text), `GlassStatusRowSkeleton` while loading; with `onTap` the card swells while pressed (`GlassPressSwell` + `GlassPressGlow`, no grey ink) |
| Bottom nav | `GlassNavBar(items: [GlassNavItem(icon, activeIcon, label)], index:, onChanged:, blur:, dark:, active:, inactive:)` in `SizedBox(height: 64)` + `RepaintBoundary`; `floatingLens: true` = glass lens that rests INSIDE the bar as a macOS-Dock highlight (`GlassKnob(soft: true)`: normal glass edge + shadow like the glass buttons, half the glossy top, no second rim on the lens over the label; a fainter edge (0.55, no gloss, no shadow) read as flat: "kenapa tidak muncul dikit saja 3D-nya, seperti tombol-tombol itu") and lifts past the bar when held (1.45×; leave ~8 dp around it), `fill: kGlassFill` = fully clear bar |
| Segmented choice | `GlassSegmentedControl<T>(segments: [GlassSegment(value:, label:)], selected:, onChanged:)`; `floatingThumb: true` = grey track + glass pill thumb that RESTS INSIDE the track (`GlassKnob(soft: true)`) and becomes a bubble past the track ONLY while pressed/dragged (`GlassKnob.insetLiftScale`); the user: at rest or once selected it must look normal, never a bubble (same for the nav lens) |
| Slider | `GlassSlider(value:, onChanged:, min:, max:, divisions:, semanticsLabel:, semanticFormatterCallback:)` (glass pill thumb, lifts from the first touch, also held still, settles `GlassKnob.settleDelay` after a tap) |
| Switch | `GlassSwitch(value:, onChanged:, activeColor:, semanticsLabel:)` (fixed `GlassSwitch.size` 64×32; thumb 38×24 RESTS INSIDE the 64×28 track, bubble only while pressed, `GlassKnob.insetLiftScale`). Rule for every knob (nav, segmented, slider, switch): normal at rest / once selected, bubble only while touched |
| Custom control thumb | `GlassKnob(lifted:, liftScale:)` inside a sized box (own blur + lens, rim, shadow; solid in Standard); `overContent: true` = pure lens on top of the content it marks (no fill/blur/shadow, magnifies and bends the label under it); pair it with a normal knob of the same size UNDER the label (readable base over bright content), and leave the lens out where the lens shader is unavailable |
| Progress | `GlassProgressBar(value:, color:)` |
| Modal sheet / dialog | `showAppModalBottomSheet`, `showAppDialog` (never raw `showModalBottomSheet`/`showDialog` in a glass app); close button: `GlassSheetCloseButton(tooltip:)` at `Positioned(top: inset, right: inset)` in a header that draws `GlassSheetSurface.dragHandle` itself (open with `showDragHandle: false`), title top `titleTopFor(context, style)`, right padding `trailingSpace` (concentric with the 38 dp corner) |
| Fixed title over scrolling body | `GlassSinkHeader` (sheet; `divider: true` = hairline under the title, the user wants it on every bottom sheet title; content-height sheets use `overlayHeader: false, expand: false`, like the example's Filters sheet), `GlassBar` / `GlassStickyHeader` / `GlassPinnedHeaderDelegate` (pages) |
| Lens distortion on custom glass | `GlassLensDistortion`; inside a blurred sheet wrap the body in `GlassLensFrame`; `magnify:` (> 1) magnifies what is under the glass (the layer then replaces what is under it, so nothing shows doubled inside translucent sheets) |
| Glass edge on a custom painter | `paintGlassEdge(canvas, rrect, rect, dark:)` (see 4b); never draw your own outline/border on glass |
| Buttons | Plain `FilledButton` / `ElevatedButton` / `OutlinedButton` / `TextButton` / `IconButton`; the theme makes them glass (see 4a) |
| Colors | `GlassColors.primaryFor(dark:)`, `textFor`, `textSecondaryFor`, `hairlineFor`, `success/info/error` |
| Current appearance | `GlassAppearanceScope.of(context)` → `isGlass`, `blurOn`, `transparency` |

## 4a. Buttons (iOS 26 glass, via the theme)

`LiquidGlassTheme.light/dark/apply` styles buttons with `glassButtonStyle`,
which draws a real glass surface (`ButtonStyle.backgroundBuilder`): own
backdrop blur, sheen, bright rim, lens distortion at the edges, brighter when
pressed. Write normal Material buttons; do not wrap them in `LiquidGlass`.

| Button | Liquid Glass look | Standard look |
| --- | --- | --- |
| `FilledButton` / `ElevatedButton` in a clear brand/red/green color | tinted glass (glassProminent), white label | solid fill |
| `OutlinedButton`, grey/white/transparent background | clear glass pill, label in the button's color | grey pill |
| `TextButton` | clear glass pill, normal text color | plain (unchanged) |
| `IconButton` | clear glass circle | plain (unchanged) |

- One-off styled button: `style: glassButton(context, ElevatedButton.styleFrom(backgroundColor: ...))`
  (`outlined: true` for clear glass). Never set `backgroundColor` on a theme
  button and expect a solid fill in the glass look: the Material stays
  transparent so the blur can see the page.
- Icon buttons inside an `InputDecorator` (e.g. `suffixIcon` show-password)
  stay plain automatically.
- To drop the glass surface from one button (label only, no fill, e.g. an
  inline link): `style: ButtonStyle(backgroundBuilder: (context, states, child) => child!)`.
- `LiquidGlassTheme.light/dark` give `FilledButton` the brand color
  (`GlassColors.primaryFor`), not the seeded tonal primary, so it stays
  tinted in dark mode. With `apply(existingTheme)`, the existing theme's
  button background decides whether a button is prominent.

## 4b. Glass look (decided with the user, keep it)

- Edge (`paintGlassEdge`, used by every glass surface): NOT an outline,
  and NOT thick: match the macOS menus / Control Center (the user compared
  it with the macOS Wi-Fi menu). A translucent specular HAIRLINE right on
  the edge (`_edgeLine` 0.5 dp, no blur; top alpha dark 0.36 / light 0.7,
  sides x0.2, bottom x0.45; 0.8 dp with sides x0.35 still read as a frame
  in dark: "bisakah semua bordernya tipis lagi agar lebih terlihat glass"),
  plus a very faint bevel inside it (band = 15%
  of the shortest side, 2–6 dp; light dark 0.10 / light 0.25 at the top,
  shade dark 0.14 / light 0.03 at the bottom); the LEFT and RIGHT sides
  stay neutral. No dark outer line. Light is translucent white (takes the
  color of what is behind, never a theme-blue rim). History: a strong
  bevel looked like 3D plastic, and a 1.2 dp bright line plus a 3–10 dp
  bevel looked "kaku dan terlalu tebal". Flat rims (`glassButtonRim`, input
  rims) stay faint too (dark 0.16 / 0.12) and 0.5 dp wide in glass; the
  light theme's dark hairline (0x0F172A 7%) uses `_edgeLine` too.
- Tappable list rows in a glass card (example `SectionRow`): NO swell (rows
  only highlight on iOS/macOS). A rounded highlight (hairline token) drawn
  above the card, reaching `AppSpace.tight` into the card padding and
  inset half of that from the row top/bottom like a macOS menu item, via
  `InkWell(onHighlightChanged, NoSplash, transparent highlight)` over the
  full row; `MergeSemantics` + `Semantics(button: true)`.
- Glass FLOATING over scrolling content (nav bar, floating action, the
  example's Reserve bar) uses `blurScale: GlassMaterial.barBlurScale` (and
  `fill: GlassMaterial.barFill` when it carries text), never the plain
  Transparency values: at 100% those are 0 (no blur) and the content behind
  runs into the labels. If glass "has no blur", first check the
  saved Transparency on the simulator (the user changes it in the app).
- The example app is English + Indonesian (`AppStrings.of(context)`, a
  `LocalizationsDelegate` in `example/lib/core/app_strings.dart`; every
  language implements every text, so nothing mixes) with Settings >
  Language (System / English / Indonesia). New texts go into BOTH
  languages; stay data uses enums with `labelOf(s)` (category, amenity,
  country). Never mix languages on one screen (user's complaint).
- Bottom sheets FLOAT (iOS 26, the user's reference "lebih rapi dan
  profesional"): `showAppModalBottomSheet` defaults to `floating: true`
  (8 dp margin sides + bottom, radius 38 all around, full glass edge,
  soft outer shadow, content padding = safe area minus the margin);
  `floating: false` = old edge-to-edge sheet with
  `paintGlassEdge(topOnly: true)` (an all-around edge on an edge-to-edge
  tall sheet read as a border frame). Filters sheet uses
  `showDragHandle: true`.
- Clear glass chips / steppers: `GlassDecor.chip/clearSurface(alpha:
  GlassMaterial.controlClearFillOf(dark:))`, filled like the buttons; the
  bare clear rim read as an outline. Dark uses 0.12 white (the dark control
  fill 0.425 on WHITE glass turned into a light grey pill).
- Glass button swell: Flutter clips a button with a `backgroundBuilder` to
  its `shape` (`Clip.antiAlias` by default), so the theme uses
  `_GlassButtonShape` (a StadiumBorder whose `getOuterPath` is the fully
  swollen pill, `copyWith` keeps the class). With a plain StadiumBorder only
  the label grew and wide buttons lost their glass edge while held.
  To check held states on the simulator, temporarily force
  `pressed = !disabled` in `_GlassButtonSurface` (or `lifted: true` on a
  knob), screenshot, restore, and pixel-diff against the rest shot (an
  identical diff means the restart did not pick the change up).
- Custom glass controls (chips, stepper pill) swell like buttons with
  `GlassPressSwell(pressed:)`: chip = `GlassPressSwell` > transparent
  `Material` > `Ink(decoration: glass)` > `InkWell(onHighlightChanged,
  splashFactory: GlassPressGlow.splashFactory)` (an InkWell over a
  DecoratedBox paints its ink UNDER the glass and outside the swell);
  stepper = `WidgetStatesController` per IconButton, setState only when the
  pressed value changes (buttons report disabled during build). A clipping
  parent needs room: the Explore chip row uses a ClipRect a little wider
  than its scroll view (`clipBehavior: Clip.none`).
- Glass text fields (search): wrap in `GlassTouchSwell` (Listener-based:
  swells while a finger rests, settles on up or past `kTouchSlop`). Focus
  only brightens the edge (`GlassInputBorder(focused: true)`).
- The lens layer is clipped to the glass RRect (`glass_lens_distortion.dart`
  `pushClipRRect`). A rect clip showed a dark square around pills inside
  sheets (the shader passes its own backdrop texture through outside the
  glass, and inside a sheet that texture is not the sheet). Keep it rounded.
- Header lenses (`GlassBar`, `GlassSinkHeader`) switch on at FULL strength
  the moment content scrolls behind (`edges: scrolled ? bottomOnly :
  bottomOnly * t`); only blur/fill fade in (user: distortion must be active
  "langsung tanpa jeda", text entering must bend right away).
- Lens edge mapping (`shaders/glass_lens.frag`): OUTWARD refraction. The rim
  samples up to `u_bend`·`u_edge` OUTSIDE the glass (`src = z +
  n·u_bend·u_edge·(1−t)²`, `u_bend` 0.6, dispersion 3·k), compressed into
  the rim; always monotonic. Content approaching bends into the rim before
  touching, nothing under the glass is hidden. History (user picked from a
  4-variant comparison): inward stretch (old, `z − n·0.45·u_edge·k`) was
  the most dramatic but HID content within ~10 dp of the edge ("sudah
  terpotong sedikit ... belum muncul"); edge-anchored magnify (`u_bend`
  0.8 × t(1−t)²) hid nothing but looked plain ("distorsinya kayak biasa
  saja"); mixing actual content in looked like a faded double image.
- Bar lens band = nav bar recipe: `GlassBar.lensDepthFor(height)` = 0.42 ×
  height clamped 24–48 dp (GlassStickyHeader passes its measured height,
  pinned delegate its height, AppBar background via LayoutBuilder; sink
  header title glass and overlay lens use it too; the sheet scroll bar is
  36 dp, all refracting). User: header distortion must be as visible as
  the nav lens ("seperti navigation di swipe ... nampak sekali"), while
  transparency rules stay (nav 100%, sticky header 98% blur floor).
- Forcing a scrolled page for screenshots with `initialScrollOffset` trips
  `GlassStickyHeader._onScroll` (setState during layout, known issue) and
  can blank the frame; prefer judging the dark/light frame that rendered.
- Never wrap content that holds glass in a layer that is always on
  (`ShaderMask`, `Opacity` < 1, `ColorFiltered`): a `BackdropFilter`
  inside reads only that layer's pixels, so the glass turns into a grey
  pill (the Appearance sheet thumb looked unlike the Settings page thumb;
  `GlassSinkHeader` now pushes its mask only while it fades the body,
  `_SinkMask`). Compare a control in a sheet with the same control on a
  page by sampling pixels.
- Pressed list rows (example `SectionRow`): a clear glass pill
  (`GlassKnob(soft: true)`, inset `AppSpace.tight`, fading in 120 ms via
  `onHighlightChanged`, no splash/highlight color), like the segmented
  thumb; the user asked for this instead of a grey or hairline highlight.
- Button rows in sheets: secondary button at its own width, the main one
  `Expanded` with `maxLines: 1` (Indonesian labels are long; a wrapped
  "Tampilkan 6 penginapan" looked unprofessional).
- The floating nav lens and floating segmented thumb: a normal knob UNDER
  the selected icon/label (readable base; a clear lens alone made the blue
  label unreadable over the orange photos on Explore) plus
  `GlassKnob(overContent: true)` ON TOP, so the selected label shows
  magnified and bent through the lens, also inside sheets.
- Check the Explore tab (photos behind the nav bar) and the Filters sheet
  in both themes after changing glass: bright content is where readability
  and edge problems show.
- Press feel (user's request): pressing/dragging a tab or segment lifts
  the lens into a big clear bubble exactly like the slider thumb while
  dragged (nav `_liftScale` 1.25, segmented 1.3, slider 1.3, switch 1.2);
  after a tap it stays lifted ~260 ms while it moves. Glass buttons swell
  while pressed/held (`_GlassButtonSurface`): 1.1× for small buttons, at
  most 16 dp wider for wide ones (checked in the Filters sheet: a full 1.1×
  made "Show stays" touch the sheet edge and "Clear"). The lens layer reads its
  on-screen rect (transforms included), so scaling glass keeps the bend on
  its edge. Never put a `LayoutBuilder` inside the button surface (the
  swell reads its size while painting, `_RenderSwell`): `AlertDialog`
  asks its actions for intrinsic sizes and the dialog would fail to show.
- Dialogs (`showAppDialog`) are a pane of glass like the macOS menus (the
  user liked the transparent dialog): `_DialogBackdrop` blurs ONLY behind
  the dialog's own Material (first `RenderPhysicalShape`, clipped to its
  shape); the page around stays sharp under the barrier. The shape paints
  `paintGlassEdge` (not an outline).
- ALL glass over moving content (fixed headers, sheet's fixed title, nav
  bar, floating bars, modal sheets, dialogs) follows the Transparency
  setting (user: content scrolling behind must keep showing "sesuai
  persen", globally, recognized by the lens at the edges):
  `GlassMaterial.barFill` = `overlayFillFloor` 0.2 + Transparency fill
  (theme color: white light / `darkBackground` dark), `barBlurScale` =
  `blurScale` floored at `overlayBlurFloor` = blur of 98%
  (`overlayBlurMaxTransparency`, ≈0.15; 0.3 ≈ 97% made the lens distortion
  look "buram sekali" at 100%). MODAL glass (sheet surface, its
  `GlassSinkHeader` title glass/sink glass, `_SheetScrollLens` bar, dialog
  backdrop + dialog theme fill) uses `GlassMaterial.modalFill` /
  `modalBlurScale` = overlay glass at min(Transparency, 96)
  (`modalMaxTransparency`; user: "modalnya jangan mengikuti persen, cukup
  di 96%"; capped, not fixed, so 90% stays the clearest text). At 98% blur
  the cards behind a sheet showed through clearly. History: Transparency - 5
  hid the page ("belum tembus"); zero blur made the Filters sheet and the
  dialog text run into the page text; a clear fill + the 1.7 saturation
  boost turned sheets blue ("kebiruan, seharusnya glass full sesuai
  tema"), so sheets, dialogs and fixed headers blur with
  `glassFilterOf(saturate: false)`. Never `themedFillFor(barFill)` (milky
  pane, 0.6 at the new fill).
- Text fields in the glass theme use `GlassInputBorder`: a glass pill with
  `paintGlassEdge`, like the macOS Spotlight field (the user compared it);
  no flat outline, focus = brighter edge, error = error line on top. After
  glass changes, open the Settings dialog at 100% AND below (e.g. 95% set
  in memory only with `glass.value = glass.value.copyWith(transparency:
  95)`, never saved).
- Controls are always glass (user's request): buttons and all thumbs use
  `GlassMaterial.controlFillOf(dark:)` / `controlBlurScale` (fixed at the
  95% default, NOT the Transparency setting: no solid white pill, no
  invisible glass at 100%); lifted thumbs `controlLiftedFill`. Labels and
  icons on clear glass get `glassLabelHalo(dark:)` so they stay readable
  over bright content instead of making the glass dense. Knobs carry a
  glossy vertical sheen (white 0.6 light / 0.16 dark at the top, clear by
  60%): without it a 30% glass knob over the grey track looked like a flat
  grey pill ("mana efek kacanya, malah jadi abu-abu").
- Distortion everywhere glass sits over content: nav bar, sticky/sink
  headers, sheets, buttons, knobs, floating actions. The Appearance sheet
  uses `floatingThumb: true` and `GlassSlider`.
- Blur filter order: `glassFilter` applies the saturation BEFORE the blur
  (`compose(outer: blur, inner: color)`). The other order runs the color
  filter on Impeller's downsampled blur texture and shows blocks behind the
  nav bar. `LiquidGlass(saturate: false)` = blur without color boost.

## 5. Rules (from the user's global UI rules)

- One style for light and dark; only contrast adapts. Verify both themes,
  in Liquid Glass and Standard, before finishing.
- Floating/sticky glass over scrolling content must stay readable with blur
  off; the package handles this (overlay fill/blur floors, solid without
  blur). Do not lower that opacity by hand.
- Lens distortion needs Impeller (iOS, Android with Impeller). Elsewhere it
  falls back to plain glass; never fake it with extra layers.
- Glass drawn on top of a `GlassLensDistortion` must use its own backdrop:
  `LiquidGlass(grouped: false, ...)`. A grouped blur (`BackdropFilter.grouped`)
  reads the shared `BackdropGroup` snapshot taken at the first glass card on
  screen, before the lens is drawn, so the distortion disappears while the
  page scrolls (and content painted later is missing behind the glass).
- Do not copy package files into the project; import
  `package:thy_liquid_glass/thy_liquid_glass.dart`.
- Pages under an `IndexedStack` keep animating when hidden: wrap each tab
  in `TickerMode(enabled: i == tab, ...)` (the indeterminate
  `GlassProgressBar` would otherwise run forever and break
  `pumpAndSettle`).

## 6. Verify

```sh
flutter analyze
flutter test
```

Then run the app (or the package example) in light and dark. The lens only
shows on a real Impeller device/simulator, not in widget tests.

- `simctl` cannot tap or scroll. To see parts of a screen that need
  scrolling or a tap (buttons at the bottom, dialogs, sheets), render a
  temporary golden test (load Roboto/MaterialIcons from the Flutter SDK's
  `bin/cache/artifacts/material_fonts`, `--update-goldens`), look at the
  PNGs, then delete the test and shots. Blur, sheen and tint show there; the
  lens does not.
- Hot reload a `flutter run` started in the background (no stdin):
  `kill -USR1 <flutter_tools pid>` (`-USR2` = hot restart). A shader
  change (`shaders/glass_lens.frag`) is picked up by a hot restart.
- Theme switch without tapping: `xcrun simctl ui <udid> appearance dark`
  (`light` to go back); screenshot with `xcrun simctl io <udid> screenshot`.
  To show another tab of the example, set `int _tab = <i>;` in
  `example/lib/app/home_shell.dart` temporarily (back up first and restore
  it, default 0); to show a sheet, open it from a temporary post-frame
  callback, then restore the file.
- On this Mac the simulator window is Xcode's `DeviceHub.app`
  (`/Applications/Xcode.app/Contents/Applications/DeviceHub.app`); there is
  no `Simulator.app`.

## 7. Changing the package itself

Work in `~/Develop/liquid_glass` (package `thy_liquid_glass`, main library
`lib/thy_liquid_glass.dart`; export new files there):

- Keep public names backward compatible (add optional params with safe
  defaults); every app using the path dependency picks changes up directly.
- Shader asset path inside the package is
  `packages/thy_liquid_glass/shaders/glass_lens.frag` (declared in its
  `pubspec.yaml`).
- Flutter 3.50 deprecates `package:flutter/material.dart` (use
  `material_ui`); pub.dev analyzes with the latest stable and took 10
  points for it (0.1.0). Every `material.dart` import in `lib/` and `test/`
  carries `// ignore: deprecated_member_use` on the line above; do the same
  in new files. Do NOT move to `material_ui` yet: its `ThemeData`/`Theme`/
  routes are separate types, so apps still on `flutter/material` (nearly
  all) could not pass `LiquidGlassTheme` to their `MaterialApp`. To see
  pub.dev's analysis, clone Flutter at the version the score page names
  into the scratchpad and run `dart analyze --no-plugins .` on a copy of
  the package without `example/`.
- The SharedPreferences key prefix stays `liquid_glass_`
  (`GlassAppearanceController.defaultKeyPrefix`) so saved settings survive
  the rename; do not change it.
- The package and example are formatted with `dart format` (user's
  decision, for full pub.dev points). Keep it that way: run
  `dart format lib test example/lib example/test` after every change;
  `dart format --output=none --set-exit-if-changed ...` must report 0
  changed.
- Run `flutter analyze && flutter test` in the package and
  `flutter analyze && flutter test` in `example/`, update `CHANGELOG.md` and
  `README.md`, bump `version` when releasing.
- Score check like pub.dev: copy the package without `build/` and
  `.dart_tool/` to the scratchpad and run
  `dart pub global run pana --no-warning <copy>`, or read
  `https://pub.dev/api/packages/thy_liquid_glass/score` after a release.
- Release flow (only when the user asks for a release): bump `version`
  (semver; a breaking public API change = minor bump while < 1.0), add a
  CHANGELOG entry, analyze + test + `dart format` check,
  `dart pub publish --dry-run` (0 warnings, clean git), commit, push, tag
  `v<version>` and push the tag. Then the USER runs `dart pub publish`
  (Google login in the browser; no pub credentials on this Mac). Never run
  `dart pub publish` yourself: a published version is permanent (it can
  only be retracted or the package discontinued).
- Screenshots: `screenshots/*.webp` (light | dark pair per screen, 360 px
  per phone, rounded corners, listed under `screenshots:` in
  `pubspec.yaml`, max 10) and `screenshots/animated/*.webp` (animated, kept out of
  the archive by `screenshots/animated/.pubignore`; README loads every
  image by absolute `raw.githubusercontent.com/.../main/...` URL so it
  works on pub.dev). To refresh them: temporarily force the scene in the
  example (tab, open sheet, `ScrollController.animateTo`, timers for
  control values; back up the files first and restore + `git grep` for
  the hack after), English locale, `xcrun simctl status_bar <udid>
  override --time 9:41 ...`, screenshot light and dark, record with
  `xcrun simctl io <udid> recordVideo --codec=h264`, extract frames with
  ffmpeg (`fps=20,scale=480:-1:flags=lanczos`, 2x the 240 px README
  width) and save an animated WebP with Pillow (`save_all`, 50 ms,
  `quality` 85, 70 for busy scrolling; about 1–3.5 MB each), then
  `status_bar clear`. Not GIF: 256 colors band the glass blur and looked
  broken ("pecah"); an HD GIF was 28 MB. simctl cannot touch, but held states (hold
  bubble) can be recorded with synthetic touches from a temporary file in
  the example: find the control's rect by walking
  `WidgetsBinding.instance.rootElement` for its widget type, then
  `GestureBinding.instance.handlePointerEvent(PointerDownEvent /
  PointerMoveEvent every 16 ms / PointerUpEvent)` with one pointer id and
  real `timeStamp`s, plus an `IgnorePointer` finger circle (30 dp, white
  ~28%) in the root `Overlay` so viewers see the hold
  (`nav-hold-bubble.webp`, `controls-hold-bubble.webp`).
