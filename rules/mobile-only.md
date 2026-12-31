### Put the main action where a thumb reaches
**Tell:** The button people came for sits in the top corner of a tall phone.  
**Fix:** Move the main action to the bottom of the screen, above the home indicator. Leave the top for the title and back. In a form, M5 wins: the action goes right after the last field, above the keyboard. If there is already a bottom tab bar, keep the action quiet above it or inline so short phones do not lose space to stacked bars.  
**Keep:** Rare or destructive actions at the top, where nobody taps them by accident.

### Make everything tappable big enough
**Tell:** A 16px close icon, or three small links in a row.  
**Fix:** Give each target at least 44 by 44 pt on iPhone and 48 by 48 dp on Android, with about 8 between them. The icon can stay small if the padding around it responds too.  
**Keep:** Links inside a sentence.

### Show the main places in a tab bar
**Tell:** Everything hidden behind a menu icon, like a small website.  
**Fix:** Put the three to five places people visit most in a bar at the bottom, each with a word under its icon. Move the rest into the last tab. If the app's navigation lives in files you cannot see, list the tabs you would add. Do not build a bar that goes nowhere (if an existing menu already has unwired items, keep them quiet and list them rather than inventing fake screens).  
**Keep:** A single-purpose app that needs no navigation at all.

### Do not shrink the desktop
**Tell:** A six-column table in tiny type, or a sidebar squeezed beside the content.  
**Fix:** Rebuild it for one column. Turn each table row into a row with the name, the one number that matters and a way to open the rest.  
**Keep:** Wide things people really need whole, such as a seat map. Let those pan and zoom.

### Keep the keyboard off the field
**Tell:** You tap a field and the keyboard covers it, or hides the only button.  
**Fix:** Scroll the focused field into view and keep the next action above the keyboard. Check on the shortest phone you support.  
**Keep:** Nothing. This one is always a bug.

### Open the right keyboard
**Tell:** A full letter keyboard for a phone number or a six-digit code.  
**Fix:** Ask for the matching keyboard and turn on autofill, including for one-time codes.  
- Web: `inputmode="numeric"`, `type="email"`, `autocomplete="one-time-code"`. Keep fields at 16px or more, or iPhone browsers zoom the page.
- React Native: `keyboardType`, `textContentType`, `autoComplete`.
- SwiftUI: `.keyboardType(.numberPad)`, `.textContentType(.oneTimeCode)`.
- Compose: `KeyboardOptions(keyboardType = KeyboardType.Number)`.
- Flutter: `keyboardType`, `autofillHints`.

**Keep:** The letter keyboard for postcodes and codes that contain letters.

### Respect the edges of the phone
**Tell:** A button under the home indicator, or a title behind the camera.  
**Fix:** Let color and photos run to the edge, and keep text and controls inside the safe area. Add your own padding to the inset instead of replacing it. On React Native, wrap the screen in `SafeAreaView` or the project's safe-area provider.  
**Keep:** Full-screen photos, video and games, with their controls still inside.

### Use a sheet, not a floating box
**Tell:** A small desktop dialog in the middle of the screen, with a tiny X.  
**Fix:** Bring the task up from the bottom with a visible Close or Cancel. Use a full screen when it has more than a few fields.  
**Keep:** The system alert for a short yes or no that cannot be undone.

### Never make a swipe the only way
**Tell:** Delete, archive or close only works if you guess the gesture.  
**Fix:** Offer the same action as a button, in a menu or on the detail screen. The swipe is the shortcut.  
**Keep:** Gestures everyone already uses, such as scrolling and pinching a map.

### Ask for permission when it is needed
**Tell:** Notifications, location and contacts, all requested before the first screen.  
**Fix:** Ask at the moment it makes sense, after the tap that needs it, and say what they get. The app should still work if they say no. If nothing seems to use a permission, search the whole project, then suggest removing the request.  
**Keep:** An app that cannot do its one job without it, such as a camera.

### Skip the welcome carousel
**Tell:** Four slides of illustrations and slogans before you can do anything.  
**Fix:** Open on the first useful screen, with sample or empty content that shows what to do. Ask for an account when there is something to save.  
**Keep:** Setup the app truly needs, such as choosing a language.

### Do not stack bars on bars
**Tell:** A header, tabs, a search box, filter chips and a banner, with two rows of content left.  
**Fix:** Keep one bar. Let the rest scroll away with the content, and bring it back when the person scrolls up.  
**Keep:** A total or a checkout button that has to stay in view.

### Do not cover the content
**Tell:** A floating button sits on the last row, or a chat bubble on top of the price.  
**Fix:** Put the action in the bar. If it must float, add room at the end of the list so the last row clears it.  
**Keep:** Map controls.

### Do not hide help behind hover
**Tell:** An info icon that needs a mouse, or a control that only appears on hover.  
**Fix:** Show the text if it matters. If it does not, delete it. Controls stay visible or live in a menu.  
**Keep:** Long-press extras that repeat something reachable elsewhere.

### Let text grow
**Tell:** At a larger text size, words are cut off or sit on top of each other.  
**Fix:** Start body text at 16 or 17. Use the system's text styles or `rem`, let rows get taller, and stack things side by side when they no longer fit.  
**Keep:** Tab bar labels at a fixed size, if they open a larger preview.

### Bring people back to their place
**Tell:** You open an item, go back, and the list is at the top again with the filters gone.  
**Fix:** Keep the scroll position, the filters and any half-written text. Make the system back gesture do what the back button does.  
**Keep:** A fresh start after someone finishes or cancels.

### Work on a bad connection
**Tell:** A blank screen or an endless spinner on a train.  
**Fix:** Show what was there last time and say when it was updated. Keep what the person wrote, and send it when the connection returns.  
**Keep:** Blocking for things that must be live, such as a payment, with a clear reason.

### Use the phone's own controls
**Tell:** A hand-made date wheel, share menu or dropdown that almost works.  
**Fix:** Use the system picker, share sheet and switch. People know them, and they already work with large text and screen readers.  
**Keep:** A custom control for something the system does not have.
