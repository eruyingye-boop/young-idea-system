---
name: obsidian-business-idea-generator
description: Use when the user asks for business ideas, product ideas, side-business ideas, monetization ideas, or "何か事業アイデアない" from saved Obsidian materials such as X posts, articles, YouTube notes, transcripts, links, screenshots, or rough memos.
---

# Obsidian Business Idea Generator

## Core Job

Turn a user's saved Obsidian materials into concrete business ideas. The user should only need to put interesting X posts, articles, YouTube notes, transcripts, links, or rough memos into the vault and ask:

> 何か事業アイデアない？

Run James Webb Young's five stages internally. Do not make the user operate five separate steps.

## Expected Vault

Prefer this folder structure when it exists:

```text
00_Inbox/
10_Sources/
20_Insights/
30_Business_Ideas/
40_Shaped_Outputs/
```

If these folders are missing, use the closest obvious folders or tell the user which folders to create. Do not scatter files randomly.

## Workflow

1. **Gather:** Read recent or user-specified files from `00_Inbox/`, `10_Sources/`, and any explicitly provided folder.
2. **Digest:** Extract reusable signals:
   - customer pain
   - repeated behavior
   - market shift
   - workflow bottleneck
   - tool gap
   - audience with money or urgency
   - surprising quote, example, or data point
3. **Incubate:** Combine signals across unrelated materials. Look for tensions such as "people want X but avoid Y" or "tools exist but adoption is still hard."
4. **Eureka:** Generate 5 to 10 business ideas. Favor ideas a solo creator, AI駆動塾 member, or small operator could test quickly.
5. **Shape:** For each idea, include:
   - idea name
   - target user
   - problem
   - offer
   - why now
   - first MVP
   - first X post hook
   - monetization path
   - source materials
   - confidence: High / Medium / Low

## Output

Write the result to `30_Business_Ideas/YYYY-MM-DD_business_ideas.md` unless the user asks for another path.

Use Japanese by default. Keep the tone direct and practical.

## Business Idea Quality Bar

Reject or down-rank ideas that are:

- too generic, like "AI tool for productivity"
- impossible for a small team to test
- not connected to saved source material
- missing a paying user
- only interesting as content, not a business

Prefer ideas with:

- a narrow buyer
- a painful workflow
- a distribution route through X, note, community, newsletter, or existing audience
- a clear first manual version
- source traceability

## If Material Is Thin

If fewer than three useful source signals exist, still produce ideas if the user asks, but label them `Low evidence` and ask for more X posts, articles, YouTube notes, or customer observations.

## Final Response

After writing the file, summarize only:

- output path
- top 3 ideas by confidence
- what material would improve the next run
