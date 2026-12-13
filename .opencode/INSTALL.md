# Installing justgreg in OpenCode

## Native plugin install (recommended)

Add justgreg to your `opencode.json` and restart OpenCode. The bundled `.opencode/plugins/justgreg.js` loader automatically registers all 15 skills, creates slash commands for each skill, and injects `rules/AGENTS.md` + `harnesses/opencode/AGENTS.md` (core rules, native approval UI, and OpenCode tool mappings) into top-level sessions while skipping child subagents.

- **OpenCode V1:**
  ```json
  {
    "plugin": ["justgreg@git+https://github.com/sudocarlos/justgreg.git"]
  }
  ```
- **OpenCode V2 (2.0.4+):**
  ```json
  {
    "plugins": ["justgreg@git+https://github.com/sudocarlos/justgreg.git"]
  }
  ```

To also enable the `implementer` subagent, copy `harnesses/opencode/agents/implementer.md` into `~/.config/opencode/agents/`.

## Manual copy install (alternative)

```bash
mkdir -p ~/.config/opencode/skills ~/.config/opencode/agents
cp -R skills/* ~/.config/opencode/skills/
cp harnesses/opencode/agents/implementer.md ~/.config/opencode/agents/implementer.md
```

Then merge `rules/AGENTS.md` and `harnesses/opencode/AGENTS.md` into `~/.config/opencode/AGENTS.md`.
