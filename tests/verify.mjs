import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const rootDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

function readText(relPath) {
  return fs.readFileSync(path.join(rootDir, relPath), "utf8");
}

function readJson(relPath) {
  return JSON.parse(readText(relPath));
}

function walkFiles(dir) {
  const results = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      results.push(...walkFiles(full));
    } else {
      results.push(full);
    }
  }
  return results;
}

test("all JSON manifests and hook configs parse cleanly and resolve existing paths", () => {
  assert.equal(fs.existsSync(path.join(rootDir, "plugin.json")), false, "root plugin.json should be removed");

  const jsonFiles = [
    ".antigravity-plugin/plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    ".agents/plugins/marketplace.json",
    "hooks.json",
    "hooks/claude-code-hooks.json",
    "hooks/codex-hooks.json",
    "package.json",
  ];
  const parsed = Object.fromEntries(jsonFiles.map((f) => [f, readJson(f)]));

  assert.equal(parsed[".claude-plugin/marketplace.json"].name, "justgreg-marketplace");
  assert.equal(parsed[".agents/plugins/marketplace.json"].name, "justgreg-marketplace");
  const codexSource = parsed[".agents/plugins/marketplace.json"].plugins[0].source;
  assert.deepEqual(codexSource, { source: "local", path: "./" });
  assert.ok(Array.isArray(parsed["hooks.json"]["justgreg-antigravity-rules"].SessionStart));

  const versions = [
    parsed[".antigravity-plugin/plugin.json"].version,
    parsed[".claude-plugin/plugin.json"].version,
    parsed[".claude-plugin/marketplace.json"].plugins[0].version,
    parsed[".codex-plugin/plugin.json"].version,
    parsed["package.json"].version,
  ];
  assert.equal(new Set(versions).size, 1, `version mismatch across manifests: ${versions.join(", ")}`);

  const referencedPaths = [
    parsed[".antigravity-plugin/plugin.json"].logo,
    parsed[".claude-plugin/plugin.json"].hooks,
    ...parsed[".claude-plugin/plugin.json"].agents,
    parsed[".codex-plugin/plugin.json"].skills,
    parsed[".codex-plugin/plugin.json"].hooks,
    parsed[".codex-plugin/plugin.json"].interface.logo,
    codexSource.path,
    parsed["package.json"].main,
  ];
  for (const rel of referencedPaths) {
    assert.ok(fs.existsSync(path.join(rootDir, rel)), `missing referenced path: ${rel}`);
  }
});

test("SessionStart hook emits Antigravity JSON and Claude Code / Codex hookSpecificOutput JSON", () => {
  const script = path.join(rootDir, "hooks/session-start.mjs");
  const core = readText("rules/AGENTS.md").trim();

  const agyOut = execFileSync(process.execPath, [script, "antigravity"], { encoding: "utf8" });
  const agyJson = JSON.parse(agyOut);
  assert.equal(agyJson.injectSteps.length, 1);
  assert.equal(
    agyJson.injectSteps[0].systemMessage.systemMessage,
    readText("harnesses/antigravity/AGENTS.md").trim(),
  );
  assert.equal(
    agyJson.injectSteps[0].systemMessage.systemMessage.includes("# Hard rules"),
    false,
    "Antigravity SessionStart must not duplicate rules/AGENTS.md",
  );

  const claudeOut = execFileSync(process.execPath, [script, "claude-code"], { encoding: "utf8" });
  const claudeJson = JSON.parse(claudeOut);
  assert.equal(claudeJson.hookSpecificOutput.hookEventName, "SessionStart");
  assert.equal(
    claudeJson.hookSpecificOutput.additionalContext,
    `${core}\n\n${readText("harnesses/claude-code/AGENTS.md").trim()}`,
  );

  const codexManifest = readJson(".codex-plugin/plugin.json");
  const codexHooks = readJson(codexManifest.hooks);
  const codexCommand = codexHooks.hooks.SessionStart[0].hooks[0].command;
  const codexOut = execFileSync("/bin/sh", ["-c", codexCommand], {
    cwd: path.dirname(rootDir),
    encoding: "utf8",
    env: { PATH: path.dirname(process.execPath), PLUGIN_ROOT: rootDir },
  });
  const codexJson = JSON.parse(codexOut);
  assert.equal(codexJson.hookSpecificOutput.hookEventName, "SessionStart");
  assert.equal(
    codexJson.hookSpecificOutput.additionalContext,
    `${core}\n\n${readText("harnesses/codex/AGENTS.md").trim()}`,
  );

  const invalid = spawnSync(process.execPath, [script, "../etc/passwd"], { encoding: "utf8" });
  assert.notEqual(invalid.status, 0, "invalid harness argument must fail");
});

test("OpenCode V1 and V2 entrypoints load 15 skills and gate composed rule injection on child sessions", async () => {
  const { default: plugin } = await import("../index.js");
  const { loadSkills, loadRules } = await import("../.opencode/plugins/justgreg.js");

  const skills = loadSkills();
  assert.equal(skills.length, 15, `expected 15 skills, got ${skills.length}`);
  assert.deepEqual(
    skills.map((s) => s.id),
    [...skills.map((s) => s.id)].sort(),
    "loadSkills() should return deterministically sorted skills",
  );
  const expectedRules = `${readText("rules/AGENTS.md").trim()}\n\n${readText("harnesses/opencode/AGENTS.md").trim()}`;
  assert.equal(loadRules(), expectedRules);

  // V2 setup() verification
  const registeredSkills = [];
  const registeredCommands = [];
  const prompted = [];
  const v2Hooks = new Map();
  const sessions = new Map([
    ["root-1", { id: "root-1" }],
    ["child-1", { id: "child-1", parentID: "root-1" }],
  ]);

  await plugin.setup({
    skill: { transform: async (fn) => fn({ add: (s) => registeredSkills.push(s) }) },
    command: { transform: async (fn) => fn({ add: (c) => registeredCommands.push(c) }) },
    session: {
      get: async (id) => sessions.get(id),
      hook: async (name, fn) => v2Hooks.set(name, fn),
      prompt: async (args) => prompted.push(args),
    },
  });

  assert.equal(registeredSkills.length, 15);
  assert.equal(registeredCommands.length, 15);
  assert.ok(v2Hooks.has("context") && v2Hooks.has("compaction"));

  await registeredCommands[0].execute({ sessionID: "root-1" });
  assert.equal(prompted.length, 1);
  assert.equal(prompted[0].sessionID, "root-1");
  assert.equal(prompted[0].text, `Load and execute the \`${registeredCommands[0].name}\` skill.`);

  await registeredCommands[0].execute({ sessionID: "root-1", prompt: { text: "extra context" } });
  assert.equal(prompted.length, 2);
  assert.equal(
    prompted[1].text,
    `Load and execute the \`${registeredCommands[0].name}\` skill.\n\nextra context`,
  );

  const rootEvent = { sessionID: "root-1", system: [] };
  await v2Hooks.get("context")(rootEvent);
  assert.equal(rootEvent.system.length, 1);
  assert.equal(rootEvent.system[0].text, expectedRules);
  await v2Hooks.get("compaction")(rootEvent);
  assert.equal(rootEvent.system.length, 1);

  const childEvent = { sessionID: "child-1", system: [] };
  await v2Hooks.get("context")(childEvent);
  assert.equal(childEvent.system.length, 0, "child subagent session must not receive controller rules");

  // V1 server() verification
  let flakyCalls = 0;
  const v1 = await plugin.server({
    client: {
      session: {
        get: async ({ path: { id } }) => {
          if (id === "flaky-child") {
            flakyCalls += 1;
            if (flakyCalls === 1) return { error: "transient failure" };
            return { data: { id: "flaky-child", parentID: "root-1" } };
          }
          return { data: sessions.get(id) };
        },
      },
    },
  });

  const config = {};
  await v1.config(config);
  assert.equal(config.skills.paths.length, 1);
  assert.equal(Object.keys(config.command).length, 15);

  const v1RootOut = { system: ["base system prompt"] };
  await v1["experimental.chat.system.transform"]({ sessionID: "root-1" }, v1RootOut);
  assert.equal(v1RootOut.system.length, 1);
  assert.ok(v1RootOut.system[0].includes(expectedRules));

  const v1ChildOut = { system: ["base system prompt"] };
  await v1["experimental.chat.system.transform"]({ sessionID: "child-1" }, v1ChildOut);
  assert.equal(v1ChildOut.system[0], "base system prompt");

  const v1FlakyFirst = { system: ["base system prompt"] };
  await v1["experimental.chat.system.transform"]({ sessionID: "flaky-child" }, v1FlakyFirst);
  assert.equal(flakyCalls, 1);
  assert.ok(v1FlakyFirst.system[0].includes(expectedRules));

  const v1FlakySecond = { system: ["base system prompt"] };
  await v1["experimental.chat.system.transform"]({ sessionID: "flaky-child" }, v1FlakySecond);
  assert.equal(flakyCalls, 2, "transient { error } response must not be cached");
  assert.equal(v1FlakySecond.system[0], "base system prompt");

  const v1FlakyThird = { system: ["base system prompt"] };
  await v1["experimental.chat.system.transform"]({ sessionID: "flaky-child" }, v1FlakyThird);
  assert.equal(flakyCalls, 2, "resolved child session should be cached");
  assert.equal(v1FlakyThird.system[0], "base system prompt");
});

test("rules/AGENTS.md is harness-neutral and all 4 harnesses/<harness>/AGENTS.md files are symmetrical", () => {
  const core = readText("rules/AGENTS.md");
  for (const leak of ["Antigravity", "Claude Code", "Codex", "OpenCode", "Harness Tool Mapping ("]) {
    assert.equal(core.includes(leak), false, `rules/AGENTS.md must not mention ${leak}`);
  }

  const targets = [
    ["harnesses/antigravity/AGENTS.md", "# Harness Tool Mapping (Antigravity)", ["ask_question", "RequestFeedback"]],
    ["harnesses/claude-code/AGENTS.md", "# Harness Tool Mapping (Claude Code)", ["AskUserQuestion", "EnterPlanMode", "TaskCreate"]],
    ["harnesses/codex/AGENTS.md", "# Harness Tool Mapping (Codex)", ["request_user_input", "update_plan"]],
    ["harnesses/opencode/AGENTS.md", "# Harness Tool Mapping (OpenCode)", ["question", "read-only plan mode", "subagent"]],
  ];

  for (const [relPath, heading, tokens] of targets) {
    const text = readText(relPath).trim();
    assert.ok(text.startsWith(heading), `${relPath} must start with ${heading}`);
    assert.equal(text.includes("# Hard rules"), false, `${relPath} must not duplicate core rules`);
    for (const token of tokens) {
      assert.ok(text.includes(token), `${relPath} missing native tool token ${token}`);
    }
    assert.ok(text.includes("- **Worktrees:**"), `${relPath} missing the symmetrical Worktrees bullet`);
  }
});

test("rule, planning skills, and gitscout share the same open-source search trigger and plan line", () => {
  const scope = ["adds or replaces a feature, skill, script, tool or module", "bug fixes, docs and small edits"];
  const shared = [...scope, "**Existing projects searched**"];
  for (const relPath of [
    "rules/AGENTS.md",
    "skills/plan-workflow/SKILL.md",
    "skills/implement/SKILL.md",
    "skills/gitscout/SKILL.md",
  ]) {
    const text = readText(relPath);
    for (const phrase of shared) {
      assert.ok(text.includes(phrase), `${relPath} missing shared phrase: ${phrase}`);
    }
  }
  const description = readText("skills/gitscout/SKILL.md").match(/^description: (.*)$/m)[1];
  for (const phrase of scope) {
    assert.ok(description.includes(phrase), `gitscout description missing shared phrase: ${phrase}`);
  }
});

test("skills and harnesses pass strict shell hygiene with no duplicate skill overlays", () => {
  for (const harness of ["antigravity", "claude-code", "codex", "opencode"]) {
    assert.equal(
      fs.existsSync(path.join(rootDir, "harnesses", harness, "skills")),
      false,
      `unexpected duplicate skills dir under harnesses/${harness}/skills`,
    );
  }

  const globalForbidden = ["/Users/", "--body-file -", "harnesses/<your-harness>/skills"];
  const codeForbidden = ["~/", "$(", "<<"];
  const files = [
    ...walkFiles(path.join(rootDir, "skills")),
    ...walkFiles(path.join(rootDir, "harnesses")),
  ];
  for (const file of files) {
    const text = fs.readFileSync(file, "utf8");
    const rel = path.relative(rootDir, file);
    for (const pattern of globalForbidden) {
      assert.equal(text.includes(pattern), false, `${rel} contains forbidden pattern: ${pattern}`);
    }
    const isCode = /\.(py|js|mjs|cjs|sh|toml)$/.test(rel);
    const codeSnippets = isCode
      ? [text]
      : [...text.matchAll(/```(?:bash|sh|zsh|python|py|js|javascript)\r?\n([\s\S]*?)```/g)].map((m) => m[1]);
    for (const snippet of codeSnippets) {
      for (const pattern of codeForbidden) {
        assert.equal(snippet.includes(pattern), false, `${rel} code contains forbidden pattern: ${pattern}`);
      }
    }
  }

  const pyCheck = spawnSync(
    "python3",
    ["-B", "-c", "import ast, sys; ast.parse(open(sys.argv[1], encoding='utf-8').read())", path.join(rootDir, "skills/gitscout/scripts/gitscout.py")],
    { encoding: "utf8" },
  );
  assert.equal(pyCheck.status, 0, pyCheck.stderr);
});

test("gitscout.py offline unit checks cover scoring, CLI flags, normalization, JSON output, and error semantics", () => {
  const pyUnitScript = `
import contextlib, datetime, io, json, sys
sys.path.insert(0, sys.argv[1])
import gitscout

assert gitscout.forge_score(0, 0, 0) == 0.0
assert gitscout.forge_score(2, 99, 9) == 25.0
assert gitscout.forge_score(1, -5, -10) == 10.0

fixed_today = datetime.date(2026, 12, 13)
assert gitscout.forge_score(1, 0, 0, updated="2026-10-01", today=fixed_today) == 12.0
assert gitscout.forge_score(1, 0, 0, updated="2026-01-15", today=fixed_today) == 11.0
assert gitscout.forge_score(1, 0, 0, updated="2025-06-01", today=fixed_today) == 10.0
assert gitscout.forge_score(1, 0, 0, updated="2023-08-25", today=fixed_today) == 8.0
assert gitscout.forge_score(1, 0, 0, updated="2026-10-01", archived=True, today=fixed_today) == 7.0
assert gitscout.forge_score(1, 0, 0, updated="not-a-date", today=fixed_today) == 10.0

assert gitscout.normalize_repo("octocat/hello-world") == "octocat/hello-world"
assert gitscout.normalize_repo("https://github.com/octocat/hello-world/") == "octocat/hello-world"
assert gitscout.normalize_repo("https://github.com/octocat/hello-world.git") == "octocat/hello-world"
assert gitscout.normalize_repo("github.com/Octocat/Hello-World") == "Octocat/Hello-World"

out = io.StringIO()
try:
    with contextlib.redirect_stdout(out):
        gitscout.main(["--version"])
    raise AssertionError("expected SystemExit for --version")
except SystemExit as exc:
    assert exc.code == 0
    assert out.getvalue().strip() == f"gitscout {gitscout.VERSION}"

for help_argv in (["--help"], ["search", "--help"], ["peek", "--help"], ["tree", "--help"]):
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            gitscout.main(help_argv)
        raise AssertionError(f"expected SystemExit for {help_argv}")
    except SystemExit as exc:
        assert exc.code == 0
        assert "Examples:" in out.getvalue(), f"missing Examples in {help_argv}"

for bad_argv in (["search", "   "], ["search", ""], ["search", "python", "-n", "0"], ["peek", "octocat/hello-world", "README.md", "--max", "0"], ["tree", "octocat/hello-world", "--max", "0"]):
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            gitscout.main(bad_argv)
        raise AssertionError(f"expected SystemExit for {bad_argv}")
    except SystemExit as exc:
        assert exc.code == 2, f"expected exit 2 for {bad_argv}, got {exc.code}"
        assert err.getvalue().strip(), f"expected stderr message for {bad_argv}"

for bad_repo in ("", "noslash", "owner/", "/name", "a/b/c", "bad repo/name", "owner/name\\t", "https://gitlab.com/a/b", "https://github.com/a/b/tree/main"):
    for fn in (
        lambda r=bad_repo: gitscout.cmd_peek(r, ["README.md"], ref="main"),
        lambda r=bad_repo: gitscout.cmd_tree(r, ref="main"),
    ):
        err = io.StringIO()
        try:
            with contextlib.redirect_stderr(err):
                fn()
            raise AssertionError(f"expected SystemExit for repo {bad_repo!r}")
        except SystemExit as exc:
            assert exc.code == 2, f"expected exit 2 for {bad_repo!r}, got {exc.code}"
            assert err.getvalue().strip()

def forbid_resolve(_repo):
    raise AssertionError("resolve_repo must not be called when ref is supplied")

orig_resolve = gitscout.resolve_repo
orig_http_get = gitscout.http_get
orig_github_json = gitscout.github_json
seen_urls = []
try:
    gitscout.resolve_repo = forbid_resolve
    def fake_http_get(url, timeout=20, headers=None):
        seen_urls.append(url)
        return b"hello world\\n"
    def fake_github_json(path, timeout=20):
        seen_urls.append(path)
        return {"tree": [{"type": "blob", "size": 12, "path": "README.md"}, {"type": "blob", "size": 5, "path": "a.txt"}], "truncated": False}, None
    gitscout.http_get = fake_http_get
    gitscout.github_json = fake_github_json

    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        gitscout.cmd_peek("https://github.com/octocat/hello-world.git", ["README.md"], ref="feat/a#1", max_chars=5)
    assert seen_urls[-1] == "https://raw.githubusercontent.com/octocat/hello-world/feat/a%231/README.md"
    assert "https://github.com/octocat/hello-world" in out.getvalue()
    assert "truncated" in err.getvalue()
    assert "truncated" not in out.getvalue()

    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        gitscout.main(["--debug", "peek", "https://github.com/octocat/hello-world", "README.md", "--ref", "main", "--json"])
    assert gitscout.DEBUG is True
    peek_json = json.loads(out.getvalue())
    assert peek_json["repo"] == "octocat/hello-world"
    assert peek_json["files"][0]["content"] == "hello world\\n"

    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        gitscout.cmd_tree("octocat/hello-world", ref="feat/a#1", max_entries=1)
    assert seen_urls[-1] == "/repos/octocat/hello-world/git/trees/feat/a%231?recursive=1"
    assert "octocat/hello-world@feat/a#1" in out.getvalue()
    assert "showing 1 of 2" in err.getvalue()
    assert "showing 1 of 2" not in out.getvalue()

    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        gitscout.main(["tree", "https://github.com/octocat/hello-world", "--ref", "main", "--max", "1", "--json"])
    assert gitscout.DEBUG is False
    tree_json = json.loads(out.getvalue())
    assert tree_json["repo"] == "octocat/hello-world"
    assert tree_json["total"] == 2
    assert len(tree_json["entries"]) == 1
    assert "showing 1 of 2" in err.getvalue()

    # Network/API failures must exit 1 (not 2) across tree, peek, and search
    gitscout.github_json = lambda path, timeout=20: (None, "HTTP 503")
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            gitscout.cmd_tree("octocat/hello-world", ref="main")
        raise AssertionError("expected SystemExit on tree API failure")
    except SystemExit as exc:
        assert exc.code == 1, f"expected exit 1 on tree API failure, got {exc.code}"
        assert "HTTP 503" in err.getvalue()

    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            gitscout.main(["search", "alpine", "--github-only"])
        raise AssertionError("expected SystemExit when all requested search forges fail")
    except SystemExit as exc:
        assert exc.code == 1, f"expected exit 1 when search fails, got {exc.code}"
        assert "HTTP 503" in err.getvalue()

    def failing_http_get(url, timeout=20, headers=None):
        raise OSError("network down")
    gitscout.http_get = failing_http_get
    out, err = io.StringIO(), io.StringIO()
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            gitscout.cmd_peek("octocat/hello-world", ["README.md"], ref="main", as_json=True)
        raise AssertionError("expected SystemExit when all peek paths fail")
    except SystemExit as exc:
        assert exc.code == 1, f"expected exit 1 when all peek paths fail, got {exc.code}"
        assert json.loads(out.getvalue())["files"][0]["error"] == "OSError"
        assert "fetch failed" in err.getvalue()
finally:
    gitscout.DEBUG = False
    gitscout.resolve_repo = orig_resolve
    gitscout.http_get = orig_http_get
    gitscout.github_json = orig_github_json
`;

  const pyUnit = spawnSync(
    "python3",
    ["-B", "-c", pyUnitScript, path.join(rootDir, "skills/gitscout/scripts")],
    { encoding: "utf8" },
  );
  assert.equal(pyUnit.status, 0, pyUnit.stderr || pyUnit.stdout);
});
