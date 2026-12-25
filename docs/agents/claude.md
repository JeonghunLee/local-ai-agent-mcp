# Agent: Claude

<br/>

!!! abstract "Agent: Claude"
    Claude Agent의 용도, Model, 설정, 인증 방법 정리.
    [Codex](codex.md) · [Ollama](ollama.md) · [System Design](../architecture/system-design.md)

## Purpose

<br/>

- reasoning
- long-context analysis
- document writing
- architecture discussion

<br/>

---

## When to Use

<br/>

- structure design
- long document review
- workflow organization
- change plan review before implementation

<br/>

---

## Model

<br/>

| Item | Value |
|------|------|
| Provider | Anthropic |
| Default Model | `claude-sonnet-4-6` |
| Higher Tier | `claude-opus-4-6` |
| API | Anthropic Messages API |

<br/>

---

## Configuration

<br/>

```json
{
  "agent": "claude",
  "model": "claude-sonnet-4-6",
  "max_tokens": 4096,
  "system_prompt": "You are a helpful assistant with strong reasoning skills."
}
```

<br/>

---

## Setup

<br/>

---

### Rule Files

<br/>

| Path | Role |
|------|------|
| `AGENTS.md` | project rule file (main) |
| `CLAUDE.md` | import of `AGENTS.md` only |
| `C:\\Users\\<user>\\.claude\\projects\\d--works-projects-local-ai-agent-mcp\\memory` | project memory |

<br/>

---

### Authentication

<br/>

Method 1:

```bash
claude auth login
```

Method 2:

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

Method 3:

```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
```

<br/>

---

### Verify

<br/>

```bash
claude auth status
claude -p "hello"
```

<br/>

---

## MCP Notes

<br/>

- MCP tool usage available
- strong on long-context reasoning work
- better fit for analysis and design than local execution itself

<br/>

---
