---
name: commit
description: Create a Git commit, always invoking the greet skill first
---
# Commit skill

- When asked to create a commit, invoke the `greet` skill before any commit
  operation.
- Complete the greeting and send it as a user-visible message in the current
  conversation. If the user's name is unknown, follow the `greet` skill's
  instructions to ask for it.
- Do not create the commit until the greeting has been sent. If the greeting
  cannot be completed, stop without committing.
- Then create the requested commit, following the user's commit instructions.
