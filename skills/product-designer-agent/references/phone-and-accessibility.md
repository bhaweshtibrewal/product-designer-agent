# Phone pass and accessibility checks

## Phone pass (about 390 px wide, every screen)

- [ ] Buttons, fields and tabs are at least 44 px tall. Check the real computed size, not the class name.
- [ ] Form field text is at least 16 px, so mobile browsers do not zoom on focus.
- [ ] Small icons get a larger invisible hit area.
- [ ] Lists stay as rows. Nothing scrolls sideways.
- [ ] Sticky bars leave room for the content and the on-screen keyboard.

## Accessibility

- [ ] Text contrast meets WCAG AA: 4.5:1 for normal text, 3:1 for large text and for icons and control borders.
      Compute it on every surface and tint the text sits on, in every theme, with a contrast tool or the formula in
      WCAG 2.2 (relative luminance).
- [ ] Status is never shown by colour alone. Use a dot plus a label, or an icon plus a label.
- [ ] Focus order follows reading order.
- [ ] Every control has an accessible name.
- [ ] Reduced motion shows a still frame.
- [ ] Nothing important is smaller than the system's minimum type size.

## Example rules from one design system (follow your own)

These are examples of house rules a system might set. Use them only if your system says so.

- Menus open from the screen's own top bar, not a floating button.
- Urgent items (an approval waiting) come before the main stream in focus order.
- Reduced transparency makes translucent surfaces solid.

## Common anti-patterns to avoid unless the system allows them

- Toasts for important events that users must not miss.
- Floating action buttons that cover content.
- Shimmer skeletons that promise a layout the data does not fill.
- Motion on page load and numbers that count up for show.
- Example anti-pattern: coloured stripes on one edge of a card to signal status. Many systems prefer a dot or icon
  plus a label.
