Sent: 2026-11-30 08:19 ET

# F8 Duplication in cluster C12 (owner question)

Generated 2026-11-30 08:19 ET.

| Tool | Output | Renderer |
|---|---|---|
| PowerPoint to Images (#117) | JPG/PNG per slide, zip | pptxRasterize |
| PowerPoint to HTML, Exact look (#116) | HTML with slide pictures | pptxRasterize (same) |
| PowerPoint to GIF/Video (#115) | GIF/MP4 | pptxRasterize (same) |
| PowerPoint to PDF (raster path) | PDF | pptxRasterize (same) |
| Presentation Converter | Deck formats (pptx/odp/pdf); does **not** output images | different |

The pictures are the same renderer as HTML Exact look, so the F1 hidden-object leak, the F4 remote fetch and the WebKit picture race appear in all four. Keeping the separate tool pages is good for search intent ("ppt to jpg", "ppt to png"). Fix once in the shared renderer.
