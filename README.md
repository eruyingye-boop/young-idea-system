# Young Idea System

Obsidianに保存したX投稿、記事、YouTubeメモ、文字起こし、雑メモから、Codexで事業アイデアを出すためのSkills集です。

ユーザーの基本操作はこれだけです。

```text
このObsidian vaultから何か事業アイデアない？
```

## Included Skills

- `obsidian-business-idea-generator` - 素材から事業アイデアを生成するメインSkill
- `obsidian-material-ingest` - Inboxの素材を整理する補助Skill
- `obsidian-idea-shaper` - 事業アイデアをX投稿、note案、教材案、MVP案に変換する補助Skill

## Obsidian Template

テンプレートは `assets/obsidian-vault-template/` にあります。

```text
00_Inbox/
10_Sources/
20_Insights/
30_Business_Ideas/
40_Shaped_Outputs/
```

まず `START_HERE.md` を読んでください。

## Verify

```bash
python3 scripts/check_package.py .
```

