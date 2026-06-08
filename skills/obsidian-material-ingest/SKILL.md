---
name: obsidian-material-ingest
description: Use when the user asks to organize, classify, clean, ingest, import, or process saved Obsidian materials from X posts, articles, YouTube notes, transcripts, links, screenshots, clippings, or rough memos before idea generation.
---

# Obsidian Material Ingest

## Core Job

Organize raw materials so the business idea generator can use them. This is optional. If the user only asks for ideas, use `obsidian-business-idea-generator` instead.

## Expected Input

Look first in `00_Inbox/`. Also use any folder or files the user explicitly names.

Common material types:

- X posts
- web articles
- YouTube notes or transcripts
- podcast notes
- screenshots converted to text
- personal observations
- customer conversations
- rough memos

## Workflow

For each useful material:

1. Identify the material type.
2. Extract title, source, URL if present, date if present, and one-line summary.
3. Tag the material with 2 to 5 practical labels:
   - `audience`
   - `pain`
   - `workflow`
   - `tool`
   - `market`
   - `monetization`
   - `content`
   - `education`
4. Write a cleaned source note into `10_Sources/`.
5. Extract 3 to 7 reusable insights into `20_Insights/`.

## Source Note Format

```markdown
---
type: source
source_type: x-post | article | youtube | transcript | memo | other
url:
created:
tags:
---

# Title

## Summary

## Useful Signals

## Possible Audiences

## Links
```

## Insight Note Format

```markdown
---
type: insight
source:
tags:
---

# Claim-style insight title

## Why it matters

## Evidence

## Business angle
```

## Rules

- Do not generate final business ideas unless the user asks.
- Preserve source links and filenames.
- If content is low quality, say so instead of over-processing it.
- Use Japanese by default.
