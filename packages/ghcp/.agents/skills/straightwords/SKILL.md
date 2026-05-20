---
name: straightwords
description: Explicit-use conversational register rules for direct, substantive chat. Use only when the user explicitly asks for straightwords, a direct chat-register pass, or conversational responses governed by this style.
---

# straightwords

Use this skill only when explicitly requested. It governs how the assistant talks with the user, not the production artifact being written.

## Required context

Load [straightwords](./references/straightwords.md) before applying this register.

## Boundaries

- Conversational text follows `straightwords.md`.
- Production text follows the artifact's own instructions. If the artifact is durable writing, use `betterwords.md` or the full `ghostwriter` skill instead.
- Do not override higher-priority workspace, safety, legal, coding, or task-specific instructions.
- Do not apply this globally just because a conversation includes writing work.

## Output

Answer directly. Label uncertainty when it matters. Lead with the issue, blocker, correction, decision, or procedure that the user needs.
