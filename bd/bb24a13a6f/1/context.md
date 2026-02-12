# Session Context

## User Prompts

### Prompt 1

create a prd for "fix crawling all articles in https://openai.com/research/index/. when i ran python -m src.main, it says discoverd 0 article URLs. however when i visit the url, I can see articles as shown in the attached screenshot. In addition, there's a "Load more" button at the bottom."

### Prompt 2

Base directory for this skill: /Users/ivantang/.claude/plugins/cache/ralph-marketplace/ralph-skills/1.0.0/skills/prd

# PRD Generator

Create detailed Product Requirements Documents that are clear, actionable, and suitable for implementation.

---

## The Job

1. Receive a feature description from the user
2. Ask 3-5 essential clarifying questions (with lettered options)
3. Generate a structured PRD based on answers
4. Save to `tasks/prd-[feature-name].md`

**Important:** Do NOT start implementi...

### Prompt 3

1C, 2A, 3A, 4C.

### Prompt 4

now convert this to prd.json

### Prompt 5

Base directory for this skill: /Users/ivantang/.claude/plugins/cache/ralph-marketplace/ralph-skills/1.0.0/skills/ralph

# Ralph PRD Converter

Converts existing PRDs to the prd.json format that Ralph uses for autonomous execution.

---

## The Job

Take a PRD (markdown file or text) and convert it to `prd.json` in your ralph directory.

---

## Output Format

```json
{
  "project": "[Project Name]",
  "branchName": "ralph/[feature-name-kebab-case]",
  "description": "[Feature description from PR...

