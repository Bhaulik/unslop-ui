### Show where the keyboard is
**Tell:** Pressing Tab moves nothing you can see, because the outline was removed.  
**Fix:** Give every control a clear `:focus-visible` style that stands out on its background. Tab through the page once, in order. One control should take one Tab stop. An open dialog keeps the focus inside it and gives it back when it closes. A cookie iframe can take the first Tab; keep going and still check the page.  
**Keep:** No outline on a mouse click. `:focus-visible` already handles that.

### Make links real links
**Tell:** Cmd-click does nothing, because the row is a `div` with a click handler.  
**Fix:** Use `<a href>` for anything that goes somewhere and `<button>` for anything that does something. Opening in a new tab and copying the address then work by themselves.  
**Keep:** Nothing else. There is no good reason to fake one.

### Check the widths in between
**Tell:** Fine at 1440 and at 390, broken at 820.  
**Fix:** Drag the window slowly from wide to narrow. Fix the first thing that breaks where it breaks, not at a stock breakpoint. Cap long text at about 70 characters a line.  
**Keep:** Side scrolling inside a wide table, not on the page.

### Leave scrolling alone
**Tell:** The page glides, snaps or pins itself while you try to move.  
**Fix:** Delete the smooth-scroll script. If the page sets `scroll-behavior: smooth` on `html`, remove that too. Let the browser scroll.  
**Keep:** A map, a canvas or a horizontal gallery that scrolls inside its own box.

### Do not interrupt people who just arrived
**Tell:** A cookie box, a newsletter box, a chat bubble, an arrival modal, or a fundraising banner, before the first sentence.  
**Fix:** Show only what the law requires, small, with an equally easy "no". A legal banner still fails if it covers the primary input or most of a 390px screen. Offer the rest after someone has read or used something.  
**Keep:** An age check or a warning that has to come first. A full-viewport brand splash that is the page itself is not an interrupt. A small dismissible fundraising bar that leaves the primary action visible can stay.
