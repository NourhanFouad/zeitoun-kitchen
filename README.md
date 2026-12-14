# Zeitoun — restaurant website

A one-page site for a contemporary Egyptian kitchen in Zamalek, Cairo. Arabic
(RTL) is the primary version at `/`; English sits at `/en/`.

Static site: plain HTML, CSS and one small script. No build step, no framework,
no backend.

## What is on it

- Fixed header that solidifies on scroll, with a full-screen drawer menu on phones.
- Full-height hero with an arch motif drawn in SVG, opening hours, address and
  a charcoal-grill note, then a slow marquee of what the kitchen is about.
- A real menu: sixteen dishes across mezze, main plates and desserts, filterable
  by section, with prices in EGP, two "chef's pick / most ordered" tags, and a
  note on service charge.
- Three kitchen notes, a story section on cream paper stock with a pull quote and
  three figures, opening hours with the kitchen's closing time, address, parking,
  metro distance, map link and delivery window.
- Reservation form: party size chips, date picker (defaults to today, past dates
  blocked), time chips, name, phone and notes, which compose a WhatsApp message
  and open it.
- Sticky "book a table" bar on phones, restaurant schema.org markup, `hreflang`
  between the two languages.

## Photographs

The photographs are stock, downloaded from Pexels and served from `assets/img/` in
this repository, so nothing depends on someone else's server. They are covered by
the Pexels licence, which allows commercial use without attribution. Pexels photo
IDs: 31071253, 12181619, 28635476, 8352777, 37030068, 6631954, 24357593, 40758404.

They are placeholders for the client's own photography. On a real job every image
is replaced with photographs of that clinic's/restaurant's own rooms and dishes,
taken on site.

## What is not real

Demonstration site. The restaurant, its chef, the reviews of the menu and the
phone number (0100 000 0000) are invented; the address is a plausible Zamalek
street. Prices are realistic Cairo 2026 figures but illustrative. The reservation
form opens WhatsApp with a prepared message; nothing is sent to a server and no
table is actually booked.

## Run it

    python3 -m http.server 8080

Then open http://localhost:8080/ (Arabic) or http://localhost:8080/en/.

## Files

    index.html            Arabic page (primary)
    en/index.html         English page
    assets/css/style.css  all styling, mobile-first, dark editorial
    assets/js/main.js     drawer, menu filter, chips, reservation to WhatsApp
