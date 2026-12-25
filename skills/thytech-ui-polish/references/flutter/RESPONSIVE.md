# Flutter Responsive Playbook (ThyTech)

Proven on MyPass Vault 1.0.3 (Galaxy A03 + simulated 360x640, 411 dp, 600 dp tablet, light & dark).
Reuse the project's own size tokens (`AppSizes`, ScreenUtil `.w/.h/.sp`, etc.); the numbers below are examples, not literals to paste.

## 1. Units and tokens
- Widths/horizontal padding scale with width (`.w`), vertical gaps with height (`.h`), text with `.sp`. A fixed-height box (`52.h`) holding `.sp` text WILL overflow on short screens: give it `FittedBox(fit: BoxFit.scaleDown)` or derive its height from the content.
- Every size is a named token. One section gap token, one smaller in-group step, applied on one side only.

## 2. Fixed screens (lock / PIN / OTP / splash): never scroll
- One shared layout widget for all sibling screens, e.g. `PinScreenLayout(leading, trailing, logo, title, description, pinDisplay, attemptsHint, keypad, footer)`. Pages only pass content; they never re-implement spacing.
- Fixed-height header row (always reserved, even with no back button), so the logo never touches the top and content never shifts between pages.
- Split the body into `top` (secondary: logo, title, description) and `group` (primary: input display → conditional hint → fixed in-group gap → keypad → gap → secondary action). Lay it out with [`fixed_screen_split_fit.dart`](fixed_screen_split_fit.dart):
  1. Group at full size if `group + topReserve` fits.
  2. Otherwise group scale = `h / (group + topReserve)` (depends only on screen height, so it is identical on every sibling screen).
  3. Top content scales to the space left, down to a readable floor (`minTopScale` ≈ 0.75).
  4. Only below that floor does the group shrink further (pages with very long descriptions on 360x640).
- No `Spacer`/`Expanded` inside the group: free space lives above the group (top content is centered in it).
- Same secondary-action component on every sibling (e.g. one pill "Forgot PIN?" link), same keypad widget, same title/description styles.
- Blocked/cooldown states that replace the whole body may keep a simple `FittedBox(scaleDown)` body.

## 3. Conditional hints (attempts left, validation)
```dart
AnimatedSize(
  duration: const Duration(milliseconds: 240),
  curve: Curves.easeOutCubic,
  alignment: Alignment.topCenter,
  child: text == null
      ? const SizedBox.shrink() // zero space while hidden: no reserved empty slot
      : Padding(
          padding: EdgeInsets.only(top: AppSizes.hintGap), // ONE side only
          child: SizedBox(height: AppSizes.hintHeight, child: AnimatedSwitcher(...)),
        ),
)
```
The gap below the hint belongs to the layout (fixed in-group gap before the keypad), not to the hint. One hint component for every screen and modal that shows it; limits come from shared constants.

## 4. Verify
- Widget test (template: [`fixed_screen_split_fit_test.dart.txt`](fixed_screen_split_fit_test.dart.txt)): wrap in `ScreenUtilInit(designSize: ...)`, set `tester.view.physicalSize` + `devicePixelRatio = 1`, check:
  - no exception/overflow at 360x640, 360x800, 600x960;
  - a button inside the scaled group still receives the tap;
  - group rect is identical for short vs long descriptions.
- Device sweep without reinstalling (Android, restore afterwards; ask before touching a user's phone settings):
  ```bash
  adb shell wm size 720x1280 && adb shell wm density 320    # 360x640 dp
  adb shell wm size 1080x2400 && adb shell wm density 420   # ~411 dp tall phone
  adb shell wm size 1200x1920 && adb shell wm density 320   # 600 dp tablet
  adb shell wm size reset && adb shell wm density reset
  ```
  Capture every sibling screen per size, light AND dark, with and without the conditional hint; compare side by side (primary control same size and position) and keep the debug log free of `RenderFlex overflowed`.
