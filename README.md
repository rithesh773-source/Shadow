<div align="center">
  <img alt="Shadow" src="assets/Shadow_Horizontal_Logo.png" width="400">

  <p><i>Personal AI, On Personal Devices.</i></p>

  <p>
    <img src="https://img.shields.io/badge/python-%3E%3D3.11-blue" alt="Python">
    <img src="https://img.shields.io/badge/license-Apache%202.0-green" alt="License">
  </p>
</div>

---

> **Shadow is a rebranded derivative of [OpenJarvis](https://github.com/open-jarvis/OpenJarvis)**
> (Apache License 2.0) by Hazy Research / Stanford SAIL. It is not affiliated with or
> endorsed by the original authors. See [NOTICE](NOTICE) and [Acknowledgements](#acknowledgements).
>
> Links below that point at `rithesh773/Shadow` or `shadow.example.com` are
> placeholders: replace them with your own repository, docs site and domain.

## Why Shadow?

Personal AI agents are exploding in popularity, but nearly all of them still route intelligence through cloud APIs. Your "personal" AI continues to depend on someone else's server. At the same time, the [Intelligence Per Watt](https://www.intelligence-per-watt.ai/) research showed that local language models already handle 88.7% of single-turn chat and reasoning queries, with intelligence efficiency improving 5.3× from 2023 to 2025. The models and hardware are increasingly ready. What has been missing is the software stack to make local-first personal AI practical.

Shadow is that stack. It is a framework for local-first personal AI, built around three core ideas: shared primitives for building on-device agents; evaluations that treat energy, FLOPs, latency, and dollar cost as first-class constraints alongside accuracy; and a learning loop that improves models using local trace data. The goal is simple: make it possible to build personal AI agents that run locally by default, calling the cloud only when truly necessary. Shadow aims to be both a research platform and a production foundation for local AI, in the spirit of PyTorch.

## Installation

Pick your platform and run one command. Each installer handles [uv](https://docs.astral.sh/uv/), the Python venv, Ollama, and a starter model — about 3 minutes on broadband.

| Platform | One-liner |
|---|---|
| **macOS · Linux · WSL2** | `curl -fsSL https://rithesh773.github.io/Shadow/install.sh \| bash` |
| **Native Windows** | `irm https://rithesh773.github.io/Shadow/install.ps1 \| iex` |
| **Desktop GUI** | Download `.exe` / `.dmg` / `.deb` / `.rpm` / `.AppImage` from the [latest release](https://github.com/rithesh773/Shadow/releases/latest) |

Then `shadow` to start. The Rust extension and larger models continue downloading in the background; `shadow doctor` shows status.

Prefer to read the installer before it runs? See [Review before you run](https://rithesh773.github.io/Shadow/getting-started/install/#review-before-you-run).

Platform-specific notes (WSL2 setup, native-Windows scheduled-task service, desktop prerequisites, manual / contributor install): see the [installation docs](https://rithesh773.github.io/Shadow/getting-started/install/).

## Quick Start

```bash
shadow                          # start chatting (default: chat-simple)
shadow gui                      # start the graphical browser interface
shadow init --preset <name> --force  # replace config with a starter preset
```

`shadow gui` starts the local API server and frontend, then opens the graphical
chat interface in your default browser. It requires Node.js 22+ and is
available from a source checkout; packaged desktop installers are available
from the [latest release](https://github.com/rithesh773/Shadow/releases/latest).

> Prefix `shadow ...` with `uv run`, or `source .venv/bin/activate` first.

| Preset | What it does |
|---|---|
| `morning-digest-mac` / `morning-digest-linux` / `morning-digest-minimal` | Spoken daily briefing from email, calendar, health, news |
| `deep-research` | Multi-hop research across indexed docs with citations |
| `code-assistant` | Agent with code execution, file I/O, and shell access |
| `scheduled-monitor` | Stateful agent on a schedule with memory |
| `chat-simple` | Lightweight conversation, no tools |

Example:

```bash
shadow init --preset morning-digest-mac --force
shadow connect gdrive          # one OAuth covers Gmail / Calendar / Tasks
shadow digest --fresh          # generate and play your first briefing
```

Per-preset deep dives: [morning digest](https://rithesh773.github.io/Shadow/user-guide/morning-digest/) · [deep research](https://rithesh773.github.io/Shadow/user-guide/deep-research/) · [code assistant](https://rithesh773.github.io/Shadow/user-guide/code-assistant/) · [scheduled monitor](https://rithesh773.github.io/Shadow/user-guide/scheduled-monitor/) · [chat simple](https://rithesh773.github.io/Shadow/user-guide/chat-simple/) · or the full [quickstart guide](https://rithesh773.github.io/Shadow/getting-started/quickstart/).

### Skills

Skills teach agents how to better use tools and improve their reasoning. Every skill is a tool — agents discover them from a catalog and invoke them on demand.

```bash
# Install skills from public sources
shadow skill install hermes:arxiv
shadow skill sync hermes --category research

# Use skills with any agent
shadow ask "Use the code-explainer skill to explain this Python code: for i in range(5): print(i*2)"

# Optimize skills from your trace history
shadow optimize skills --policy dspy

# Benchmark the impact
shadow bench skills --max-samples 5 --seeds 42
```

Import from [Hermes Agent](https://github.com/NousResearch/hermes-agent) (~150 skills), [OpenClaw](https://github.com/openclaw/skills) (~13,700 community skills), or any GitHub repo. Skills follow the [agentskills.io](https://agentskills.io/specification) open standard.

See the [Skills User Guide](https://rithesh773.github.io/Shadow/user-guide/skills/) and [Skills Tutorial](https://rithesh773.github.io/Shadow/tutorials/skills-workflow/) for details.

### Built-in Agents

Shadow ships with eight built-in agents across three execution modes (on-demand, scheduled, continuous):

| Agent | Type | What it does |
|-------|------|-------------|
| `morning_digest` | Scheduled | Daily briefing from email, calendar, health, news — with TTS audio |
| `deep_research` | On-demand | Multi-hop research with citations across web and local docs |
| `monitor_operative` | Continuous | Long-horizon monitoring with memory, compression, and retrieval |
| `orchestrator` | On-demand | Multi-turn reasoning with automatic tool selection |
| `native_react` | On-demand | ReAct (Thought-Action-Observation) loop agent |
| `operative` | Continuous | Persistent autonomous agent with state management |
| `native_openhands` | On-demand | CodeAct — generates and executes Python code |
| `simple` | On-demand | Single-turn chat, no tools |

See the [User Guide](https://rithesh773.github.io/Shadow/user-guide/morning-digest/) and [Tutorials](https://rithesh773.github.io/Shadow/tutorials/) for detailed setup instructions.

Full documentation — including Docker deployment, cloud engines, development setup, and tutorials — at **[rithesh773.github.io/Shadow](https://rithesh773.github.io/Shadow/)**.

## Community

- **GitHub:** [github.com/rithesh773/Shadow](https://github.com/rithesh773/Shadow)
- **Discord:** [discord.gg/your-invite](https://discord.gg/your-invite)
- **X / Twitter:** [@your-handle](https://x.com/your-handle)
- **Docs:** [rithesh773.github.io/Shadow](https://rithesh773.github.io/Shadow/)

## Contributing

We welcome contributions! See the [Contributing Guide](CONTRIBUTING.md) for incentives, contribution types, and the PR process.

Quick start for contributors:

```bash
git clone https://github.com/rithesh773/Shadow.git
cd Shadow
uv sync --extra dev
uv run pre-commit install
uv run pytest tests/ -v
```

Browse the [Roadmap](https://rithesh773.github.io/Shadow/development/roadmap/) for areas where help is needed. Comment **"take"** on any issue to get auto-assigned.

## Acknowledgements

Shadow is built on [OpenJarvis](https://github.com/open-jarvis/OpenJarvis), developed as part of
[Intelligence Per Watt](https://www.intelligence-per-watt.ai/) at
[Hazy Research](https://hazyresearch.stanford.edu/) and the
[Scaling Intelligence Lab](https://scalingintelligence.stanford.edu/) at
[Stanford SAIL](https://ai.stanford.edu/). All credit for the underlying framework goes to its
original authors and sponsors. Shadow ships with no analytics endpoint and no auto-update
channel of its own: both are disabled until you configure them.

## Citation

If you use the underlying framework in research, please cite the original paper:

```bibtex
@misc{saadfalcon2026openjarvispersonalaipersonal,
      title={OpenJarvis: Personal AI, On Personal Devices}, 
      author={Jon Saad-Falcon and Avanika Narayan and Robby Manihani and Tanvir Bhathal and Herumb Shandilya and Hakki Orhun Akengin and Gabriel Bo and Andrew Park and Matthew Hart and Caia Costello and Chuan Li and Christopher Ré and Azalia Mirhoseini},
      year={2026},
      eprint={2605.17172},
      archivePrefix={arXiv},
      primaryClass={cs.LG},
      url={https://arxiv.org/abs/2605.17172}, 
}
```

## License

[Apache 2.0](LICENSE)
