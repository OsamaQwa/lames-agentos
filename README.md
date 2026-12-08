# LAMES AgentOS
**Build your AI workforce around your work.**

[العربية](README.ar.md) · [Start here](START.md) · [Project charter](PROJECT.md)

**Version: v0.1.0-rc.1 — public beta / release candidate, not a production release.**

AgentOS is a portable, bilingual framework for designing a project-specific AI team. It provides onboarding, role/skill design, manual handoffs, policy gates, shared JSON state, a Markdown dashboard and an optional local synthetic workflow runner. It is not an autonomous multi-agent service, and does not call an LLM or an external account.

## Start without coding
1. Create a private chat/project with your preferred assistant. Upload `STARTER.md` and the core files listed in [START.md](START.md) if supported. Do not share real personal data, secrets or private customer files.
2. Say: “Start LAMES AgentOS. Ask me one onboarding question at a time, using fictional data only. No external tools or actions.”
3. Review the profile, approve it, review the proposed team, approve it separately, then request a role-specific SKILL.md and one synthetic task. Save the outputs privately. If your assistant lacks file access, use copy/paste. Never claim a file was saved without evidence.
4. Review outputs and handoffs yourself. Follow [manual MVP guide](docs/MANUAL-MVP.md) for state, evaluation and portability. 

## Optional local test (Python 3.10+ proposed; tested on Python 3.13.5)
From the extracted repository with Python and dependencies available:
```sh
python -m unittest discover -s tests -v
python -m runtime.agentos --help
```
If dependencies are missing, you may install `requirements-dev.txt` in an isolated environment yourself; installation can require network access. Follow the exact synthetic walkthrough in the manual guide. No API key is needed. There is no deployment or cloud scheduler.

## Capabilities and limits
- Only synthetic workflows; use a single trusted local user. No sending, purchasing, publishing, external reads or spending.
- ChatGPT, Claude, Grok, Gemini and other assistants: manual instructions only, platform execution not verified. See [adapter matrix](adapters/README.md).
- State/export is plaintext; integrity hashes are not authentication. Keep data private. No automatic semantic deduplication, independent quality judgement, authenticated human approvals, multi-user isolation or secret detection. See [security policy](SECURITY.md).
- Release acceptance and remaining gates: [report](docs/release/ACCEPTANCE.md). Licensed under [Apache-2.0](LICENSE). The founder has authorized public beta publication; independent user, dependency and security reviews remain open. See [release checklist](docs/release/CHECKLIST.md).

## Repository layout
`core/` protocols · `schemas/` contracts · `templates/` starter files · `runtime/` local reference runner · `examples/` fictional fixtures · `tests/` tests · `adapters/` platform guidance · `docs/` documentation.

Do not place private workspaces in a public repository. This repository contains fictional examples only. See [contribution guide](CONTRIBUTING.md).
