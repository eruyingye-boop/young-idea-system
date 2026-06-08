---
name: obsidian-idea-shaper
description: Use when the user asks to turn a selected business idea into X posts, note article outlines, teaching material, lesson plans, lead magnets, offers, MVP plans, or product/service launch drafts.
---

# Obsidian Idea Shaper

## Core Job

Turn one generated business idea into practical launch or content assets.

Use this after `obsidian-business-idea-generator` has produced ideas, or when the user directly provides an idea.

## Output Types

Support these default outputs:

- X post
- X thread
- note article outline
- teaching lesson
- lead magnet
- MVP test plan
- product/service offer

If the user does not specify output type, create:

1. one X post hook
2. one note article outline
3. one MVP test plan

## Workflow

1. Identify the selected idea and its source materials.
2. Clarify the target audience if missing.
3. Convert the idea into the requested format.
4. Preserve the source trail.
5. Save the result to `40_Shaped_Outputs/YYYY-MM-DD_<short-title>.md`.

## Quality Bar

For X posts:

- lead with emotional or practical tension
- avoid abstract explanation in the first line
- make the target reader obvious

For note articles:

- include a concrete problem
- include examples from source materials
- include a clear reader takeaway

For MVP plans:

- prefer manual service tests before software builds
- define the first buyer, first offer, first delivery method, and first proof point

## Final Response

After writing the file, report:

- output path
- created asset types
- one suggested next action
