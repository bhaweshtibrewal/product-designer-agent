# Capturing screens and building galleries

## Capture signed-in screens with no login and no secrets

Many apps have no demo mode and redirect signed-in pages to a login screen. Use a harness:

1. On a local branch or worktree, add a temporary page outside the protected routes. It renders the screen's pure
   view component with example props.
2. Run the dev server with placeholder values for any keys the app needs at start-up.
3. Capture with a headless browser at desktop (about 1440 px) and phone (about 390 px) widths, in each theme. Decline
   cookie banners in the capture so they do not cover the screen.
   One documented command per shot (Playwright's own CLI, no script to maintain):

   ```bash
   # shots.txt: one line per shot, "<screen>-<state> <url>"
   while read -r name url; do
     for w in 1440,900 390,844; do
       for theme in light dark; do
         npx playwright screenshot --viewport-size="$w" --color-scheme="$theme" --full-page \
           "$url" "shots/${name}-${w%%,*}-${theme}.png"
       done
     done
   done < shots.txt
   ```

   Names come out as `shots/<screen>-<state>-<width>-<theme>.png`. Check `npx playwright screenshot --help` for
   your version's flags.
4. Clean up: delete the harness page, build caches and temporary browser profiles. Never commit the harness.

Never sign in to production with a real account to take a picture. If that is the only way, it needs the owner's go.

Prefer headless captures. A visible browser window can interrupt whoever is using the machine.

## Option page

Use the shared `assets/decision-page.html` template from `design-lead-agent`. This skill supplies the
options: same size, same content, a build cost line and a "lost by not picking it" line under each.

## Screen gallery (every screen, every theme)

1. List every screen from the route map.
2. Capture each at both widths, in each theme, in its main state and its single most important other state.
3. Build one `gallery.html`: one row per screen, themes side by side, with a filter by screen. Name each image by
   screen and state.
4. Run contrast and anti-pattern checks over the gallery before it goes to the decider.
