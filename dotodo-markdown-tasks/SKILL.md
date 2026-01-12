---
name: dotodo-markdown-tasks
description: Edit dotodo-format markdown task lists (usually todo.md) by creating, updating, and moving tasks across TODO/IN PROGRESS/DONE sections while preserving ids and enforcing [feature|bug] and [low|medium|high] tags. Use when the user asks to update a dotodo task file or manage tasks in the dotodo markdown format.
---

# Dotodo Markdown Tasks

## Overview

Apply the dotodo markdown task rules to update task lists without changing unrelated content or formatting.

## Guidelines

- Use the dotodo task line format:
  - `- [ ] (id:UUID) [feature|medium] Task title - Optional description`
- Status is determined by the section header:
  - `## TODO` and `## IN PROGRESS` use unchecked boxes (`- [ ]`).
  - `## DONE` uses checked boxes (`- [x]`).
- To create a task, omit `(id:...)`:
  - `- [ ] [feature|low] New task title - Description`
- To update a task, keep the existing `(id:...)` and edit title/description/type/priority as needed.
- To change status, move the entire task line to the correct section.
- Description is optional and comes after ` - ` on the same line.
- Keep `type` as `feature` or `bug` and priority as `low`, `medium`, or `high`.
- Preserve `# Project: NAME (id:UUID)` if present unless explicitly instructed to change it.

## Examples

Create:
- `- [ ] [feature|medium] Add onboarding hints - Guide new users through actions`

Update:
- `- [ ] (id:abc123) [bug|high] Fix sync race - Handle file update conflicts`

Move to done:
- `- [x] (id:abc123) [bug|high] Fix sync race - Handle file update conflicts`
