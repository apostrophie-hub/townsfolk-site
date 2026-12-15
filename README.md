# Townsfolk

Websites the whole town can use. Townsfolk is the public web studio of Apostrophie Ventures LLC.

Live at https://townsfolk.apostrophie.org (GitHub Pages, branch `main`, root).

## What is here

- `index.html`: home page, with a morning and an evening view of the town common.
- `evaluate.html`: answers for people who compare vendors.
- `towns.html`, `schools.html`, `libraries.html`, `museums.html`, `visitors.html`, `agencies.html`: one page for each kind of buyer.
- `capability.html`: capability statement. It prints on one Letter page.
- `demo/`: Wrenfield, an invented town, as a working demonstration site. It has a resident side (address lookup, bill payment, shelter booking, request tracking, events, search, library) and a staff desk (requests, page editor, alerts, search report, roles). All data is invented and nothing is sent to a server.
- `email/`: the email signature and its logo picture.
- `fonts/`: National Park, Atkinson Hyperlegible Next and Bitter, with their licenses (SIL Open Font License).
- `build/`: the scripts that write the pages.

## How to change the site

The pages are generated. Do not edit the HTML files by hand, because the next build overwrites them.

1. Edit the scripts in `build/` (`home.py`, `evaluate.py`, `sectors.py`, `capability.py`, `demo.py`, with shared parts in `build.py` and styles in `site.css`, `home.css`, `demo.css`). The demo script is `demo.js` plus `demo2.js`, and its styles are `demo.css` plus `demo2.css`.
2. Set the paths `B` (the build folder) and `O` (the output folder) at the top of `build/build.py`.
3. Run each page script with Python 3.
4. Run the checks (`axe.py`, `contrast.py`, `keys.py`) against a local server. They need Playwright, Chrome and axe-core.
5. Commit and push to `main`. The site updates in a few minutes.

## Rules

- No cookies, no trackers, no requests to other hosts.
- Every page must pass the automated accessibility test, the contrast check, the keyboard walk and the 320 pixel reflow check before a push.
- Demo tests: `t_demo.py` and `t_demo2.py` (functions), `axe_demo.py` (accessibility on every demo screen), `contrast_demo.py` (contrast).
- The logo is drawn as shapes (`build/logo2.json`). Do not type the name in a font to make a logo.
