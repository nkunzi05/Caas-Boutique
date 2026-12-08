# Caas Boutique website

Showcase site for Caas Boutique, a clothing boutique in Bulawayo. No online sales: customers enquire on WhatsApp.
Static site in `caas-boutique-vercel/` (one `index.html`), deployed by Vercel from `main` (project `caas-boutique`).
Ask the owner before pushing to `main`, because a push goes live.

## Adding new stock (every new batch)

1. **Move the previous batch out of New in.** In `index.html`, move every item in `NEW_IN` to the top of `PAST`,
   and change its `date` to `"Arrived <month>"` (the month that batch came in).
   Items in `PAST` show as extra slides on their collection's card. A collection with any `PAST` items becomes a slideshow on its own.
2. **Add the new batch to `NEW_IN`.** Group photos of the same style in different colours into one card, and name the other colours in `note`.
   Give each item `col`, the collection it belongs to: `dresses`, `sets`, `skirts`, `hats`, `fascinators`, `menswear`, `blouses`, `handbags`, `luggage` or `children`.
   If a `col` has no card in Collections yet (for example `skirts`), add an `<article class="item" data-col="...">` card for it, copying an existing card.
3. **Photos.** Save each chosen photo as `images/<key>.jpg`, add it to `IMGS`, then run `python3 tools/optimize_images.py`
   to make the fast WebP copies in `images/opt/`. The page loads only the WebP copies. Skip landscape photos for cards, because they crop badly.
4. Check the page in a browser at laptop and phone widths, then ask before pushing.
