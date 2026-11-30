Sent: 2026-11-30 14:13 ET

# F3 (P2): text meant to stay hidden appears on the slides

Generated 2026-11-30 14:13 ET. Cases A12-frontmatter, A09, A11.

| input | result |
|---|---|
| YAML front matter (`---` / `title:` / `author: SECRET-AUTHOR-126` / `marp: true` / `---`), as written by Marp, Obsidian, Hugo and Jekyll | becomes slide 1, showing every key, including the author name |
| `<!-- hidden html comment SECRET-COMMENT-126 -->` | printed on the slide |
| Marp-style notes `<!-- notes: … -->` | printed on the slide, not sent to the notes |
| remark `???` and pandoc `::: notes` | printed on the slide |
| `Note: Prices changed on 1 March.` (meant as visible text) | moved to the speaker notes (documented behaviour; P3) |

The preview shows all of this, so it is visible before Download. It is still a trap:
- Comments and front matter are where people keep drafts, owners and dates.
- Markdown from Marp or Obsidian is a main source for this tool.

**Fix**
- Skip a leading `---`…`---` YAML block, and use its `title:` as the deck title.
- Never print HTML comments, or send `<!-- … -->` to the speaker notes.
- Accept `???` and `::: notes` as notes.
