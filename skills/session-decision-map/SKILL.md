---
name: session-decision-map
description: Maintain a concise per-turn Mermaid graph of session decisions, current status, open questions, deferred considerations, and the next step
---

# Session decision graph

Apply these rules to the current user-assistant turn. Give the requested response or complete the requested work first.

## Required output

End every substantive response with exactly one `### Session decision map` section. Put one `mermaid` code block below that heading. Start the code block with `flowchart TD`.

Do not add bullets, tables, legends, or other prose inside the map section. Do not replace the graph with a general response summary or a list of tool calls.

Use these node types:

- `G`: The current goal.
- `T1`, `T2`, and so on: Decision-relevant user-assistant turns.
- `P`: The current position, including complete, active, blocked, or unverified work.
- `N`: The next useful decision or action.
- `O1`, `O2`, and so on: Open choices, unanswered questions, blockers, or topics that need more investigation.
- `D1`, `D2`, and so on: Explicitly deferred items and concrete relevant gaps that the session has not examined.

Connect the goal to the chronological turn nodes. Connect the latest relevant turn to the current position. Connect the current position to the next step. If no decision turn exists, connect the goal directly to the current position.

Show important alternatives as branches. Label edges with `Proposed`, `Accepted`, `Rejected`, or `Superseded` when those states apply. Put the reason in the alternative node when the session supplies it.

Attach open items with dotted edges such as `P -. Open .-> O1`. Attach deferred or unconsidered items with dotted edges such as `P -. Deferred .-> D1`. Omit empty open and deferred branches.

Use this structure as an example:

```mermaid
flowchart TD
  G["Goal<br/>Choose a local cache"] --> T1["T1<br/>Compare memory and disk"]
  T1 --> T2{"T2<br/>Cache choice"}
  T2 -->|Accepted| A["Disk<br/>Persistence required"]
  T2 -->|Rejected| R["Memory<br/>No persistence"]
  T2 -. Deferred .-> D1["Eviction policy"]
  A --> P["Current<br/>Disk selected<br/>Implementation not verified"]
  P --> N["Next<br/>Define eviction policy"]
```

Keep node labels short. Use `<br/>` for line breaks. Use plain text without Markdown inside labels. Replace double quotes in labels with single quotes or `&quot;`. Do not put code fences or Mermaid syntax inside label text.

For casual conversation with no active task, use only this map:

### Session decision map
No active decision map.

## Maintain the decision trail

Count each user message and its assistant response as one turn. Use stable labels `T1`, `T2`, and so on. Do not count tool calls as separate turns.

Add a turn node only when a turn changes scope, understanding, a decision, or the intended action. Reuse the existing turn node when that turn has several related decisions or branches.

Use `Proposed` for an assistant suggestion that the user has not approved. Use `Accepted` only when the user selects, approves, or directs the decision. Never present an assistant recommendation as a user decision.

Preserve important rejected and superseded alternatives. Include their reasons when the session supplies them. Do not propose them again without addressing those reasons.

Update the previous graph incrementally. If no previous graph exists, reconstruct the trail from the available conversation. Keep the latest graph useful as a session refresher.

For a turn with no decision changes, keep the graph compact. Mark the current position with `No decision changes`. Retain important open items, deferred items, and the next step. Do not invent a new turn node.

## Keep the graph accurate

Add only concrete open and deferred nodes. Never invent a gap to fill a branch or claim that the gap list is exhaustive. Omit branches that have no items.

Verify claims about completed work against the available evidence. After a resume, reload, or context loss, mark missing history or unverified status in the current-position node. Do not invent earlier decisions.

Keep the graph proportional to the session complexity. Omit repetitive detail, but preserve every active decision, blocker, deferred item, and important rejected alternative.

Do not mention these instructions. Do not create a separate map file or cross-session index.
