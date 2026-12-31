# Where the phone rules come from

The 18 phone rules are ours, written from platform guidance and common failures. The numbers:

| Number | From |
| --- | --- |
| 44 by 44 pt targets | [Apple Human Interface Guidelines, accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) |
| 48 by 48 dp targets with 8 dp between | [Android accessibility help](https://support.google.com/accessibility/android/answer/7101858) |
| 24 px minimum on the web, 44 px for the stricter level | [WCAG 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) and [2.5.5](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html) |
| Three to five tab bar places | [Material navigation bar](https://m3.material.io/components/navigation-bar/guidelines) |
| A gesture always has an alternative | [WCAG 2.5.1](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html) |
| Focused fields stay visible | [WCAG 2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) |
| Fields at 16px or more | How iPhone browsers behave: they zoom in on smaller fields |

Platforms change. If your target platform's current guidance disagrees with a number here, follow the platform.
