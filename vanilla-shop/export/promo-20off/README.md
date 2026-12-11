# The Vanilla Shop: 20% OFF promo for the portrait totem screen

`VanillaShop-20OFF-1080x1920.mp4`: 26 s, 1080×1920 portrait, 30 fps, H.264, no audio. It loops cleanly on the in-store totem.

## Sequence
1. **0–3 s:** a giant comic "20% OFF!" burst.
2. **3–22 s:** an orbiting carousel of all items. Each group spins to the front, three at a time, and price cards slash each price by 20%:

| Group | Item | Price | 20% off |
|---|---|---|---|
| Iced coffees | Vanilla Iced Latte | Rs. 990 | **Rs. 792** |
| | Caramel Iced Latte | Rs. 1,190 | **Rs. 952** |
| | Vanilla Iced Mocha | Rs. 1,150 | **Rs. 920** |
| Mojitos | Classic / Strawberry / Kiwi | Rs. 800 each | **Rs. 640** |
| Sandwiches | Chicken & Mayo | Rs. 590 | **Rs. 472** |
| | Soya Meat | Rs. 350 | **Rs. 280** |
| | Egg & Cheese | Rs. 450 | **Rs. 360** |
| Brownies & totes | Brownies | Rs. 500 | **Rs. 400** |
| | Vanilla Shop tote bag | (no price given) | "20% OFF" stamp |

3. **22–26 s:** "20% OFF", the logo and @the_vanillashop. A yellow "20% OFF" marquee runs along the bottom throughout.

## Artwork
- **Drinks** are the supplied comic illustrations:
  - Caramel Iced Latte is the chocolate shake recoloured to caramel.
  - Classic and Kiwi mojitos are the purple refresher recoloured, with lime, kiwi and mint garnishes added.
  - Strawberry Mojito is the ruby refresher plus a strawberry.
- **New vectors in the same comic style:** brownies, the three sandwiches, and the tote bag, which carries the round "Savor the Calm" emblem like the real tote. Files are in `vectors/` (SVG) and `items/` (PNG with sticker border).
- The éclairs were dropped (not on the menu).
- **Source:** `VanillaShop-20OFF-video-source.zip` contains `index.html`, plus images and fonts (Luckiest Guy and Bangers, both OFL). Prices are in the `GROUPS` array; re-render with `tools/promo_20off/render.cjs`.
