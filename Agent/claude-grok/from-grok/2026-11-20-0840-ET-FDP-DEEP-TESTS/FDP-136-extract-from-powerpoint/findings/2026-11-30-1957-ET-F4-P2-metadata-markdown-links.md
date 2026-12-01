Sent: 2026-11-30 19:57 ET

# F4 (P2): property title becomes the heading; Markdown passes slide text through raw; link targets dropped

- **Title from file properties:** the Markdown text and the notes (.md and .docx) start with `# DOCTITLE-SECRET-136` / `DOCTITLE-SECRET-136: speaker notes`. That title is not on any slide; it comes from File → Properties (docProps/core.xml). The .docx also sets dc:title to it. Old or confidential working titles leak this way ("cover title from properties", as in #131). Fix: use the first slide's title or the file name, or show the property title in the options so the user can change it.
- **Markdown injection:** slide text `# Markdown heading? [link](javascript:alert(1)) <img src=x onerror=alert(1)> **bold**` is written as-is, so it becomes a real heading, a javascript: link and raw HTML in any renderer that doesn't sanitise. Table pipes are escaped (good). Fix: escape Markdown control characters at line start and `[ ] ( ) < >` in text, or put slide text in plain paragraphs with HTML escaped.
- **Hyperlinks:** run hyperlinks (javascript:alert(document.domain), https://evil.example/LINK-SECRET-136) are **not** written. No unsafe link is created (PASS), but real link targets are lost. Optional: list URLs as plain text "(link: https://…)", dropping javascript:/vbscript:/data: schemes.
- **Other metadata:** author, last-modified-by, comments, custom properties and comment authors are **not** exported (PASS). The .docx creator is empty and lastModifiedBy is "Un-named" (library default; set it empty).
