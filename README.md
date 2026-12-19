# Session Decision Map

A harness-agnostic Agent Skill that turns session decisions into a per-turn Mermaid graph.

The map gives you a quick refresher when you move between projects and sessions. It shows the current goal, decision trail, current position, open questions, deferred items, and next step.

![Session decision map rendered by Kimi Web](assets/kimi-web.png)

## What the graph tracks

- Chronological user-assistant decision turns.
- Proposed, accepted, rejected, and superseded alternatives.
- Open questions and topics that need more investigation.
- Deferred items and concrete gaps that remain unexamined.
- The current work status and next useful step.

The map is a decision aid, not a tool-activity log. Assistant proposals remain proposals until the user approves them.

## Requirements

Use an agent harness that supports Agent Skills or equivalent prompt instructions. Use a Markdown interface with Mermaid support for visual diagrams.

Without Mermaid support, the agent still emits the graph source. Interface support and rendering vary by harness.

## Use with an Agent Skills host

Copy the skill into the skills directory for your harness:

```bash
cp -R skills/session-decision-map <skills-dir>/
```

Enable the skill through your harness. Apply it at session start or inject it into each user turn for per-turn maps.

You can also invoke it manually when your harness supports on-demand skills. Ask for a session decision map refresh.

The core skill contains no harness-specific references. Each harness owns its activation method.

## Use with Kimi Code and Kimi Web

The optional Kimi Code adapter injects the skill on every `UserPromptSubmit` event. It works in the CLI and the local `kimi web` interface.

Install the files from the repository root:

```bash
mkdir -p ~/.kimi-code/skills ~/.kimi-code/hooks
cp -R skills/session-decision-map ~/.kimi-code/skills/
cp adapters/kimi-code/hooks/session_decision_map.py ~/.kimi-code/hooks/
```

Append this block to `~/.kimi-code/config.toml`:

```toml
[[hooks]]
event = "UserPromptSubmit"
command = "python3 ~/.kimi-code/hooks/session_decision_map.py"
timeout = 5
```

Run `/reload` in existing sessions. New prompts then include the map instructions automatically.

You can also run `/skill:session-decision-map` for a manual refresh.

The hook only reads the local skill and returns prompt context. It makes no network requests and writes no session state.

## Storage and scope

The map lives in the session transcript. The skill creates no separate map files and no cross-session index.

Each map reflects the available conversation and verified work status. Missing history and unverified claims are marked instead of invented.

## Repository layout

```text
skills/session-decision-map/
  SKILL.md                         # Portable Agent Skill
adapters/kimi-code/
  hook.toml                        # Optional Kimi Code configuration
  hooks/session_decision_map.py    # Read-only prompt adapter
assets/
  kimi-web.png                     # Rendered Kimi Web example
```

## Compatibility

The Kimi Code adapter and Mermaid rendering were verified with Kimi Code 2.9.0 and local Kimi Web.

Other Agent Skills hosts can use the portable skill. Their activation and rendering behavior has not been verified in this repository.

## License

MIT. See [LICENSE](LICENSE).
