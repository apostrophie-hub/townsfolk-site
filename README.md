# Townsfolk

Websites the whole town can use. Townsfolk is the public web studio of Apostrophie Ventures LLC.

Live at https://townsfolk.apostrophie.org (GitHub Pages, branch `main`, root).

## What is here

- `index.html`: home page, with a morning and an evening view of the town common.
- `evaluate.html`: answers for people who compare vendors.
- `towns.html`, `schools.html`, `libraries.html`, `museums.html`, `visitors.html`, `agencies.html`: one page for each kind of buyer.
- `capability.html`: capability statement. It prints on one Letter page.
- `demo/`: Wrenfield, an invented town, as a working demonstration site. It has a resident side (address lookup, bill payment, shelter booking, request tracking, events, search, library) and a staff desk (requests, page editor, alerts, search report, roles). All data is invented and nothing is sent to a server.
- `work/terrance-ruth/`: case study of the Terrance Ruth campaign for mayor of Raleigh. `site/` inside it is a working showcase copy of the 2021 campaign website (marked as a showcase, `noindex`, sends nothing). `film.mp4` (720p, phones) and `film-1080.mp4` (wider screens) are the film on the home page. The home page work section is `#work`.
- `work/naacp-north-carolina/`: case study of the NC NAACP banquet book (2017 before, 2018 after) and website. `site/` inside it is a rebuilt, working showcase of the website (marked as a showcase, `noindex`, sends nothing). `film.mp4` and `film-1080.mp4` are its film on the home page.
- `work/poor-peoples-campaign/`: case study and working website showcase for the Poor People's Campaign (showcase bar, `noindex`, sends nothing). It is built on our first page designs and uses their art: "The Beginning" by Artis Lane, Herman "Kofi" Bailey's drawing for the 1968 campaign, "Harvest Talk" by Charles White, a handshake drawing, a photograph of a march with state signs (photographer unknown to us) and small photographs. The picture of "The Beginning" is from a photograph of a signed print by Swann Auction Galleries (sale 2390, lot 37). These belong to the people who made them. Keep the credits on the case study page. The block prints are ours. The campaign's name and logo belong to the campaign.
- `email/`: the email signature and its logo picture.
- `fonts/`: National Park, Atkinson Hyperlegible Next and Bitter, with their licenses (SIL Open Font License).
- `build/`: the scripts that write the pages.

## How to change the site

The pages are generated. Do not edit the HTML files by hand, because the next build overwrites them.

1. Edit the scripts in `build/` (`home.py`, `evaluate.py`, `sectors.py`, `capability.py`, `demo.py`, with shared parts in `build.py` and styles in `site.css`, `home.css`, `demo.css`). The demo script is `demo.js` plus `demo2.js`, and its styles are `demo.css` plus `demo2.css`.
   The case study is `ruth.py` (page), `ruth_site.py` (campaign site copy), `ruth_art.py` (mark, letters, street), `ruth.css` and `ruth.js`. The film is `ruth_film.py` plus `ruth_shoot.py` (60 frames a second, 6 samples in each frame for motion blur; run `all 0 2` and `all 1 2` at the same time). `wren_shots.py` takes the Wrenfield pictures for the home page.
   The NC NAACP work is `naacp.py` (page), `naacp_site.py` (website), `naacp_art.py` (cover drawn as vectors), `naacp_prep.py` (pictures and font), `naacp.css` and `naacp.js`. Its film is `naacp_film.py`, shot with `FILM=film_nc OUT=fr_nc python3 ruth_shoot.py all 0 2` and `all 1 2`.
   The Poor People's Campaign work is `poor.py` (page), `poor_site.py` (website), `poor.css`, `poor.js` and `poor_film.py`. The linocut engine is in `poor_art/`: `ink.py` (cuts), `march.py` (98 people, a strip that repeats without a seam), `blocks.py` (poster blocks), `export.py` (files for the web) and `prep.py` (fonts). The heritage pictures are in `poor_heritage/`: `sr.py` and `two.py` (enlarge a small file in steps; the models come from the open source project Upscayl and are not in this repository), `conv.py` (reads those models), `words.py` (lifts old headlines off a picture), `banner.py` (march photo), `second.py` and `face.py` (second pass; faces stay with the gentle first pass), `rosa4.py` (the painting from the signed print, the face kept close to the source), `heritage.py` (covers, cards and newspaper prints) and `tex.py` (paper, worn ink, torn edge). Rule: never let software invent a face. If a photograph is too small, print it as a newspaper dot screen.
2. Set the paths `B` (the build folder) and `O` (the output folder) at the top of `build/build.py`.
3. Run each page script with Python 3.
4. Run the checks (`axe.py`, `contrast.py`, `keys.py`) against a local server. They need Playwright, Chrome and axe-core. `worn_contrast.py` measures the worn ink headlines, which the normal contrast check cannot read.
5. Commit and push to `main`. The site updates in a few minutes.

## Rules

- No cookies, no trackers, no requests to other hosts.
- Every page must pass the automated accessibility test, the contrast check, the keyboard walk and the 320 pixel reflow check before a push.
- Fit test: `check_fit.py site`, `case`, `others` and `rest`. It finds any word that leaves the screen or its box, on 10 screen sizes, at 100, 124 and 150 percent text. Some phones enlarge text only, so test every new page with it.
- Case study test: `check_ruth.py`, `check_nc.py` and `check_pp.py` (contrast, reflow, keyboard, structure, links).
- Demo tests: `t_demo.py` and `t_demo2.py` (functions), `axe_demo.py` (accessibility on every demo screen), `contrast_demo.py` (contrast).
- The logo is drawn as shapes (`build/logo2.json`). Do not type the name in a font to make a logo.
