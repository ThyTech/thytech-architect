// ThyTech Architect — Flutter responsive template: fixed screens without scroll.
// Origin: MyPass Vault 1.0.3 shared PIN layout (verified 360x640 → 600 dp tablet, light & dark).
//
// Use for lock/PIN/OTP/splash-type screens that must fit ONE screen at any height:
//   - [group] = the primary control group (input display → conditional hint → keypad/actions →
//     secondary action), pinned to the bottom. Full size whenever it fits together with
//     [topReserve]; otherwise scaled by a factor that depends ONLY on the screen height, so the
//     primary control is identical on every sibling screen of the same device.
//   - [top] = secondary content (logo · title · description), centered in the remaining space and
//     scaled down as needed. Below [minTopScale] (text no longer readable) the group shrinks too.
// Taps on scaled children hit correctly (hitTestChildren/applyPaintTransform use the same matrix).
//
// Wire it to project tokens, never raw numbers, e.g.:
//   FixedScreenSplitFit(
//     topReserve: AppSizes.pinTopReserveHeight,   // e.g. 200.h  (height-scaled)
//     minTopScale: AppSizes.pinTopMinScale,       // e.g. 0.75   (readability floor)
//     top: Padding(... Column(logo, title, description)),
//     group: Padding(... Column(pinDisplay, attemptsHint, SizedBox(inGroupGap), keypad, gap, footer)),
//   )
// Wrap both in ONE shared screen-layout widget (e.g. PinScreenLayout) used by every sibling page;
// keep a fixed-height header row above it so leading/trailing buttons never shift the content.

import 'dart:math' as math;

import 'package:flutter/rendering.dart';
import 'package:flutter/widgets.dart';

/// Lays out [top] and [group] in the available height without scrolling (see file header).
class FixedScreenSplitFit extends MultiChildRenderObjectWidget {
  final double topReserve;
  final double minTopScale;

  FixedScreenSplitFit({
    super.key,
    required this.topReserve,
    required this.minTopScale,
    required Widget top,
    required Widget group,
  }) : super(children: [top, group]);

  @override
  RenderObject createRenderObject(BuildContext context) =>
      _RenderFixedScreenSplitFit(topReserve, minTopScale);

  @override
  void updateRenderObject(BuildContext context, _RenderFixedScreenSplitFit renderObject) {
    renderObject
      ..topReserve = topReserve
      ..minTopScale = minTopScale;
  }
}

class _SplitFitParentData extends ContainerBoxParentData<RenderBox> {
  double scale = 1;

  Matrix4 get transform =>
      Matrix4.translationValues(offset.dx, offset.dy, 0)..scaleByDouble(scale, scale, 1, 1);
}

class _RenderFixedScreenSplitFit extends RenderBox
    with
        ContainerRenderObjectMixin<RenderBox, _SplitFitParentData>,
        RenderBoxContainerDefaultsMixin<RenderBox, _SplitFitParentData> {
  _RenderFixedScreenSplitFit(this._topReserve, this._minTopScale);

  double _topReserve;
  set topReserve(double value) {
    if (value == _topReserve) return;
    _topReserve = value;
    markNeedsLayout();
  }

  double _minTopScale;
  set minTopScale(double value) {
    if (value == _minTopScale) return;
    _minTopScale = value;
    markNeedsLayout();
  }

  @override
  void setupParentData(RenderBox child) {
    if (child.parentData is! _SplitFitParentData) child.parentData = _SplitFitParentData();
  }

  @override
  Size computeDryLayout(BoxConstraints constraints) => constraints.biggest;

  @override
  void performLayout() {
    size = constraints.biggest;
    final w = size.width;
    final h = size.height;
    final top = firstChild!;
    final group = childAfter(top)!;
    final natural = BoxConstraints(minWidth: w, maxWidth: w);
    top.layout(natural, parentUsesSize: true);
    group.layout(natural, parentUsesSize: true);
    final topH = top.size.height;
    final groupH = group.size.height;

    var groupScale = math.min(1.0, h / (groupH + _topReserve));
    var topScale = topH <= 0 ? 1.0 : math.min(1.0, (h - groupH * groupScale) / topH);
    if (topScale < _minTopScale) {
      topScale = _minTopScale;
      groupScale = math.max(0.0, (h - topH * topScale) / groupH);
      if (groupScale < topScale) {
        // Extremely short screen: scale both evenly so everything still fits.
        topScale = groupScale = h / (topH + groupH);
      }
    }

    final groupPd = group.parentData! as _SplitFitParentData..scale = groupScale;
    groupPd.offset = Offset((w - w * groupScale) / 2, h - groupH * groupScale);
    final topArea = h - groupH * groupScale;
    final topPd = top.parentData! as _SplitFitParentData..scale = topScale;
    topPd.offset = Offset((w - w * topScale) / 2, math.max(0.0, (topArea - topH * topScale) / 2));
  }

  @override
  void paint(PaintingContext context, Offset offset) {
    var child = firstChild;
    while (child != null) {
      final pd = child.parentData! as _SplitFitParentData;
      final current = child;
      if (pd.scale == 1) {
        context.paintChild(current, offset + pd.offset);
      } else {
        context.pushTransform(
          needsCompositing,
          offset + pd.offset,
          Matrix4.diagonal3Values(pd.scale, pd.scale, 1),
          (ctx, o) => ctx.paintChild(current, o),
        );
      }
      child = pd.nextSibling;
    }
  }

  @override
  bool hitTestChildren(BoxHitTestResult result, {required Offset position}) {
    var child = lastChild;
    while (child != null) {
      final pd = child.parentData! as _SplitFitParentData;
      final current = child;
      final hit = result.addWithPaintTransform(
        transform: pd.transform,
        position: position,
        hitTest: (r, p) => current.hitTest(r, position: p),
      );
      if (hit) return true;
      child = pd.previousSibling;
    }
    return false;
  }

  @override
  void applyPaintTransform(RenderBox child, Matrix4 transform) {
    transform.multiply((child.parentData! as _SplitFitParentData).transform);
  }
}
