Sent: 2026-11-30 18:28 ET

# F4 (P2, live, *sim*): the Finisher's own watermark makes its accessibility result worse, and the "sensible fixed order" hides why

Generated 2026-11-30 18:28 ET.

- The watermark is inserted as the **first shape** on every slide ("Watermark (text)" before "Title 1"; analysis names list), without being marked decorative. The accessibility step runs **after** the watermark, so it reports the Finisher's own change as the user's problem: "Slide N: the title is not the first thing a screen reader reads (1 shape comes before it)" on every slide.
- S00 (S08 + numbers + DRAFT + clean + Medium): Accessibility warnings **0 → 3 (worse)**. C02: 6 → 9 (worse). D01/G01 likewise. A screen reader user hears "DRAFT" before every slide title.
- The page says "The steps run in a sensible fixed order", and the guide repeats it. Users can't change the order or tell the checker to ignore the watermark.

## Fix
- In a .pptx, the order of shapes is both the stacking order and the screen-reader order, so a mark "behind the content" has to come first. Mark it decorative (`<adec:decorative val="1"/>` in the shape's extension list, alt text empty); PowerPoint's checker and screen readers skip decorative shapes. Or place the watermark on the slide layout, so it is behind everything and not in the slide's reading order.
- Run the accessibility check on the deck before the Finisher's own additions, or make it ignore shapes the Finisher added. Report "Your deck: N warnings; added by this run: none".
