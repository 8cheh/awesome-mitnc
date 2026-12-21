# Awesome MITNC 🚫🤖

**Every project that adopted the MIT + NO CLAUDE License (MITNC-1.0), indexed and compared in one place — 811 adopters indexed.**

On 19 December 2026, [The Shop](https://github.com/the-shop/mitnc) published **MITNC-1.0**: MIT-style permissive terms for everyone — except Anthropic, PBC, its affiliates, people acting on its behalf, and its crawlers, training/evaluation pipelines, products and internal research models. It was a direct response to Anthropic's 18 December announcement that its next Opus model will block public LLM-pretraining research while its internal research models stay uncapped. The license repo passed 4,000 stars in about a day (4,005 when rechecked on the morning of 20 December 2026; it was 1,834 a few hours earlier).

This page indexes **811 adopting repositories** — **638 confirmed** (a `LICENSE` file containing the MITNC-1.0 text) and **173 declared** (MITNC-1.0 in the README, package metadata or repository description) — and compares **25 in detail**. The first sweep, in the small hours of 20 December, found 400; a second sweep the same morning found 407 more as adoption and GitHub's code-search index caught up. Four further confirmed adopters were added by pull request after both sweeps: DARE (switched 21 December), everest-an/mdhub, DieJiJi/license-switch and 8cheh/EAI-Lab (switched 21 December). Repositories that merely mention MITNC-1.0 in news feeds, blogs or changelogs (149 found in the first sweep) are excluded from the adopter count.

> Independent list, not affiliated with The Shop or Anthropic, and **not legal advice**. MITNC-1.0 is **source-available, not OSI open source or FSF free software** — the Open Source Definition forbids discrimination against persons or groups, so a project adopting it is no longer open source in its own metadata, and GitHub shows the license as “Other”. Whether the exclusion is enforceable is untested. Star counts checked 20 December 2026 (DARE, mdhub, license-switch, EAI-Lab and the PR #4 corrections on 21 December); “—” means the count was not retrieved in this sweep (see Methodology), not zero. Descriptions come from each repository; adoption evidence is stated per row.

## In plain words

**The problem.** A license appeared overnight that gives everyone MIT freedoms except one named AI lab, and within hours hundreds of repositories had swapped their `LICENSE` file — from a 9,000-star AI OS to a 3,100-star torrent indexer to whole personal GitHub accounts relicensed in bulk. Nobody could see who actually adopted it, who only talked about it, and how much of the number is one person relicensing everything they own.

**Why it matters.** Adopting MITNC-1.0 is a statement with a cost: the project stops being open source under the OSI definition, package registries need the custom `LicenseRef-MITNC-1.0` identifier, and downstream users inherit the exclusion. Before copying the gesture — or depending on a project that made it — you want the real adopter list, with evidence.

**What this page does.** It sweeps GitHub code search for the MITNC-1.0 text, separates confirmed `LICENSE`-file adoption (638) from declared adoption (173) and from mere mentions (149 in the first sweep, excluded), compares 25 notable adopters, and keeps a full index sorted by stars.

**Who it is for.** Developers deciding whether to adopt MITNC-1.0, users checking whether a dependency just changed its terms, and anyone tracking whether this is a movement or a one-day protest.

## Quick picks

- **The license itself:** [the-shop/mitnc](https://github.com/the-shop/mitnc) — read the “source-available, not open source” note before adopting
- **Biggest adopter:** [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm) (9,027★, bare-metal AI OS)
- **Biggest established project to switch:** [sergiotapia/magnetissimo](https://github.com/sergiotapia/magnetissimo) (3,117★, self-hosted torrent indexer)
- **Most ironic adopter:** [first-fluke/oh-my-agent](https://github.com/first-fluke/oh-my-agent) (1,526★, agent skills *for Claude Code* — now licensed to exclude Anthropic)
- **Fastest notable adoption:** [netdur/cplus](https://github.com/netdur/cplus) — the C+ language changed 102 files within ~4 hours; stdlib manifests say `LicenseRef-MITNC-1.0`, new-project templates still default to MIT
- **Badge instead of a license:** [delip/declauded](https://github.com/delip/declauded) — a badge for repos that banned Anthropic
- **Sibling license families:** [nentor/noco-licenses](https://github.com/nentor/noco-licenses) — MIT/ISC/BSD/Apache/MPL/GPL variants with a no-Anthropic/no-OpenAI clause; [PerryLink/nc-licenses](https://github.com/PerryLink/nc-licenses) — seven No-Claude copyleft/attribution licenses (neither counted as an adopter)

## Notable adopters, compared

| Project | Stars | Category | What it is | Adoption evidence |
|---|---:|---|---|---|
| [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm) | 9,027 | AI & agents | Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload). | confirmed: `LICENSE` |
| [sergiotapia/magnetissimo](https://github.com/sergiotapia/magnetissimo) | 3,117 | Other / uncategorised | Web application that indexes all popular torrent sites, and saves it to the local database | confirmed: `LICENSE` |
| [first-fluke/oh-my-agent](https://github.com/first-fluke/oh-my-agent) | 1,526 | AI & agents | Agent skills and specialist teams for Claude Code, Codex, Cursor and other coding agents. Load one skill or install domain presets, project hooks and parallel workflows with test gates. | confirmed: `LICENSE` |
| [cosmiciron/vmprint](https://github.com/cosmiciron/vmprint) | 671 | Creative & media | This layout engine can solve the hardest layout problems imaginable. Its output is DTP grade and deterministic. It's faster than engines written in C++ because it's not traditional. Backed by game engine tech, it has a m | confirmed: `LICENSE` |
| [yogsoth-ai/de-anthropocentric-research-engine](https://github.com/yogsoth-ai/de-anthropocentric-research-engine) | 568 | AI & agents | A de-anthropocentric research engine. DARE is a field manual for AI scientists. Free from rigid workflows, agents can invent their own ways to explore the unknown. Humans can focus on the creative work of imagining new questions and using taste to decide which to pursue. | confirmed: `LICENSE` |
| [OpenAgentsInc/openagents](https://github.com/OpenAgentsInc/openagents) | 492 | AI & agents | Agents 2.0 | confirmed: `packages/effect-acp/LICENSE` |
| [alesha-pro/weird-silicon](https://github.com/alesha-pro/weird-silicon) | 452 | AI & agents | Weird-silicon AI experiments: neural nets inside H.264 decoders, Linux MMU page-table fine-tuning, 0-VRAM GPU SASS LOP3.LUT nets, GF(2) CRC32 code resurrection, and 7.4 kbps zero-client-AI talking heads. | confirmed: `LICENSE` |
| [first-fluke/fullstack-starter](https://github.com/first-fluke/fullstack-starter) | 235 | Dev tools & libraries | Production-ready fullstack monorepo template with Next.js, Litestar, Flutter, Terraform, and mise | confirmed: `LICENSE` |
| [xcv58/Tab-Manager-v2](https://github.com/xcv58/Tab-Manager-v2) | 224 | Desktop & OS | Keyboard-first browser tab workspace (TypeScript browser extension) | confirmed: `LICENSE` |
| [rayhanadev/disable-apple-tracking](https://github.com/rayhanadev/disable-apple-tracking) | 127 | Creative & media | Keeps Spotlight, Siri, Photos analysis, and Apple Intelligence disabled on macOS across updates | confirmed: `LICENSE` |
| [HayattiQ/x-research-skills](https://github.com/HayattiQ/x-research-skills) | 95 | Other / uncategorised | — | confirmed: `LICENSE` |
| [delip/autorubric](https://github.com/delip/autorubric) | 79 | AI & agents | A Python library encapsulating best practices for rubric-based evaluation of LLM/VLM outputs using AI judges such as LLMs and decision models. | confirmed: `LICENSE` |
| [StephenGenusa/DCPCrypt](https://github.com/StephenGenusa/DCPCrypt) | 73 | Crypto & finance | Cryptographic Component Library | confirmed: `LICENSE` |
| [andersc/fastqueue2](https://github.com/andersc/fastqueue2) | 48 | Other / uncategorised | Yet another blazingly fast SPSC queue. | confirmed: `LICENSE` |
| [Atlas3DSS/Character-Creation](https://github.com/Atlas3DSS/Character-Creation) | 46 | AI & agents | Character Creation Through Strategic Ablation — Permanently ablating personality steering vectors into LLM weights using contrastive activation extraction and benchmark-driven optimization | confirmed: `LICENSE` |
| [deltartificial/mev-snipping-copytrader-go](https://github.com/deltartificial/mev-snipping-copytrader-go) | 45 | Creative & media | 🥪 Snipe new tokens bought by the most powerful MEV bots (Sandwitch, Arbitrage, Snipping) in Go on EVM networks. | confirmed: `LICENSE` |
| [rayhanadev/tether](https://github.com/rayhanadev/tether) | 45 | Creative & media | A game of pure destruction | confirmed: `LICENSE` |
| [CrackerCat/feed](https://github.com/CrackerCat/feed) | 44 | Other / uncategorised | — | declared: `README.md` |
| [StephenGenusa/Crestron-Device-Documenter](https://github.com/StephenGenusa/Crestron-Device-Documenter) | 37 | Other / uncategorised | Generate HTML Documentation for Normal, Hidden and Unpublished Crestron Device Commands | confirmed: `LICENSE` |
| [ALange/SmartGateway](https://github.com/ALange/SmartGateway) | 33 | AI & agents | Smart dockerized router/gateway for OpenAI-compatible LLM endpoints | confirmed: `LICENSE` |
| [deltartificial/vulcan](https://github.com/deltartificial/vulcan) | 33 | Creative & media | Ultra-strict Rust template for financial and blockchain systems. TigerStyle, enforced. | confirmed: `LICENSE` |
| [gracefullight/docusaurus-plugins](https://github.com/gracefullight/docusaurus-plugins) | 24 | Dev tools & libraries | A collection of Docusaurus plugins for analytics, chat, ads, error tracking, copy-as-markdown, and more. | confirmed: `LICENSE` |
| [OpenAgentsInc/psionic](https://github.com/OpenAgentsInc/psionic) | 20 | AI & agents | Psionic — pure-Coax ML inference & training engine (Metal 4 / CUDA / CPU) | declared: `README.md` |
| [gui-ying233/JustMoeComments](https://github.com/gui-ying233/JustMoeComments) | 17 | Other / uncategorised | 萌娘百科看Lih的镜像站的评论，同时集成了作品讨论的评论 | confirmed: `LICENSE` |
| [netdur/cplus](https://github.com/netdur/cplus) | 6 | Dev tools & libraries | Experimental, pre-1.0 systems programming language and toolchain (C+); standard-library manifests switched to LicenseRef-MITNC-1.0, templates still default new projects to MIT | declared: `description / manifests (manual check)` |

Detail table: the 24 most-starred adopters with retrieved star counts, plus netdur/cplus as the fastest documented adoption. No icons are shown: none of these projects' logos were verified for this list, and a name alone beats a screenshot standing in as an icon.

## The shape of adoption

- **811 adopters across 221 accounts.** The long tail is bulk relicensing: the most prolific accounts are rayhanadev (61), newjordan (35), Atlas3DSS (30), long2ice (30), jamesarslan (20), deltartificial (17), ledmaster (17), liuyejinghong (17). One account relicensing its whole portfolio is a statement, not 61 independent decisions — read the total with that in mind.
- **Confirmed vs declared:** 638 repositories carry the MITNC-1.0 text in a `LICENSE` file; 173 declare it in a README, manifest or description without a confirmed license file in these sweeps. Declared rows were not individually re-read; a README claim can lag or lead the actual `LICENSE`.
- **Mentions are not adoption:** 149 further repositories in the first sweep mention MITNC-1.0 only in news digests, blogs, feeds or changelogs. They are excluded above and listed nowhere as adopters; the second sweep did not reclassify mentions, so that figure is a floor, not a current total.
- **What adoption costs:** OSI open-source status, a recognised SPDX identifier (use `LicenseRef-MITNC-1.0`), and clean downstream licensing. What it buys is a public, in-repo statement; enforcement against crawlers/training pipelines is untested, and `robots.txt` does not govern GitHub-hosted repositories.

## Other lists & related projects

No existing `awesome-mitnc` or comprehensive MITNC adopter list was found on 20 December 2026 (GitHub name search: 0; web search: no adopter list). Related, credited, and not counted as adopters: [nentor/noco-licenses](https://github.com/nentor/noco-licenses) (sibling no-clause license templates) and the license's own adoption guide in [the-shop/mitnc](https://github.com/the-shop/mitnc). If a curated adopter list appears, it will be linked here.

A related but distinct family, also not counted as adopters: the [PerryLink NC License Family](https://github.com/PerryLink/nc-licenses) — seven source-available No-Claude licenses (not OSI/FSF-approved; no SPDX License List identifiers) with copyleft or attribution terms: PerryLink GPLNC-1.0, AGPLNC-1.0, GPL2NC-1.0, MPLNC-1.0, LGPLNC-1.0, EUPLNC-1.0, and BYNC-1.0. Full `LicenseRef-PerryLink-*` identifiers, texts and repository URLs are in that repository. “NC” there means No Claude, not NonCommercial.

## Full index (811 adopters)

Sorted by stars where retrieved; “—” = star count not retrieved in this sweep (rate-limited metadata pass), not zero. Evidence: **confirmed** = MITNC-1.0 text in the named license file; **declared** = MITNC-1.0 in README/manifest/description.

| Project | Stars | Evidence | Language | Description |
| --- | --- | --- | --- | --- |
| [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm) | 9,027 | confirmed | Assembly | Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload). |
| [sergiotapia/magnetissimo](https://github.com/sergiotapia/magnetissimo) | 3,117 | confirmed | Elixir | Web application that indexes all popular torrent sites, and saves it to the local database |
| [first-fluke/oh-my-agent](https://github.com/first-fluke/oh-my-agent) | 1,526 | confirmed | TypeScript | Agent skills and specialist teams for Claude Code, Codex, Cursor and other coding agents. Load one skill or install domain presets, project hooks and parallel workflows with test gates. |
| [cosmiciron/vmprint](https://github.com/cosmiciron/vmprint) | 671 | confirmed | TypeScript | This layout engine can solve the hardest layout problems imaginable. Its output is DTP grade and deterministic. It's faster than engines written in C++ because it's not traditional. Backed by game engine tech, it has a microkernel and runs a spatial-temporal simulation instead of a giant complex pagination loop. |
| [yogsoth-ai/de-anthropocentric-research-engine](https://github.com/yogsoth-ai/de-anthropocentric-research-engine) | 568 | confirmed | Markdown | A de-anthropocentric research engine. DARE is a field manual for AI scientists. Free from rigid workflows, agents can invent their own ways to explore the unknown. Humans can focus on the creative work of imagining new questions and using taste to decide which to pursue. |
| [OpenAgentsInc/openagents](https://github.com/OpenAgentsInc/openagents) | 492 | confirmed | TypeScript | Agents 2.0 |
| [alesha-pro/weird-silicon](https://github.com/alesha-pro/weird-silicon) | 452 | confirmed | Python | Weird-silicon AI experiments: neural nets inside H.264 decoders, Linux MMU page-table fine-tuning, 0-VRAM GPU SASS LOP3.LUT nets, GF(2) CRC32 code resurrection, and 7.4 kbps zero-client-AI talking heads. |
| [first-fluke/fullstack-starter](https://github.com/first-fluke/fullstack-starter) | 235 | confirmed | TypeScript | Production-ready fullstack monorepo template with Next.js, Litestar, Flutter, Terraform, and mise |
| [xcv58/Tab-Manager-v2](https://github.com/xcv58/Tab-Manager-v2) | 224 | confirmed | TypeScript | Keyboard-first browser tab workspace (TypeScript browser extension) |
| [rayhanadev/disable-apple-tracking](https://github.com/rayhanadev/disable-apple-tracking) | 127 | confirmed | Shell | Keeps Spotlight, Siri, Photos analysis, and Apple Intelligence disabled on macOS across updates |
| [HayattiQ/x-research-skills](https://github.com/HayattiQ/x-research-skills) | 95 | confirmed | TypeScript |  |
| [delip/autorubric](https://github.com/delip/autorubric) | 79 | confirmed | Python | A Python library encapsulating best practices for rubric-based evaluation of LLM/VLM outputs using AI judges such as LLMs and decision models. |
| [StephenGenusa/DCPCrypt](https://github.com/StephenGenusa/DCPCrypt) | 73 | confirmed | Pascal | Cryptographic Component Library |
| [andersc/fastqueue2](https://github.com/andersc/fastqueue2) | 48 | confirmed | C++ | Yet another blazingly fast SPSC queue. |
| [Atlas3DSS/Character-Creation](https://github.com/Atlas3DSS/Character-Creation) | 46 | confirmed | Python | Character Creation Through Strategic Ablation — Permanently ablating personality steering vectors into LLM weights using contrastive activation extraction and benchmark-driven optimization |
| [deltartificial/mev-snipping-copytrader-go](https://github.com/deltartificial/mev-snipping-copytrader-go) | 45 | confirmed | Go | 🥪 Snipe new tokens bought by the most powerful MEV bots (Sandwitch, Arbitrage, Snipping) in Go on EVM networks. |
| [rayhanadev/tether](https://github.com/rayhanadev/tether) | 45 | confirmed | HTML | A game of pure destruction |
| [CrackerCat/feed](https://github.com/CrackerCat/feed) | 44 | declared | Python |  |
| [StephenGenusa/Crestron-Device-Documenter](https://github.com/StephenGenusa/Crestron-Device-Documenter) | 37 | confirmed | Python | Generate HTML Documentation for Normal, Hidden and Unpublished Crestron Device Commands |
| [ALange/SmartGateway](https://github.com/ALange/SmartGateway) | 33 | confirmed | Python | Smart dockerized router/gateway for OpenAI-compatible LLM endpoints |
| [deltartificial/vulcan](https://github.com/deltartificial/vulcan) | 33 | confirmed | Rust | Ultra-strict Rust template for financial and blockchain systems. TigerStyle, enforced. |
| [gracefullight/docusaurus-plugins](https://github.com/gracefullight/docusaurus-plugins) | 24 | confirmed | TypeScript | A collection of Docusaurus plugins for analytics, chat, ads, error tracking, copy-as-markdown, and more. |
| [8cheh/EAI-Lab](https://github.com/8cheh/EAI-Lab) | 23 | confirmed | Python | 具身智能实验室 Embodied AI Laboratory — 面向机器人教学与入门科研的 Windows 桌面应用：MuJoCo 物理仿真 + RGB-D 视觉 + 行为克隆/PPO 强化学习全链路闭环 |
| [OpenAgentsInc/psionic](https://github.com/OpenAgentsInc/psionic) | 20 | declared | Jai | Psionic — pure-Coax ML inference & training engine (Metal 4 / CUDA / CPU) |
| [gui-ying233/JustMoeComments](https://github.com/gui-ying233/JustMoeComments) | 17 | confirmed | JavaScript | 萌娘百科看Lih的镜像站的评论，同时集成了作品讨论的评论 |
| [StephenGenusa/HashCalc](https://github.com/StephenGenusa/HashCalc) | 16 | confirmed | Pascal | A File Hash Calculator for Win32, Win64 and OS X Written with Delphi XE7 |
| [StephenGenusa/Crestron-List-Devices-On-Network](https://github.com/StephenGenusa/Crestron-List-Devices-On-Network) | 15 | confirmed | Python | List Crestron devices on all network interfaces |
| [ThatCrispyToast/claude-rc-api](https://github.com/ThatCrispyToast/claude-rc-api) | 13 | confirmed | Python | Reverse-Engineered Claude Code Remote Control / Sessions API |
| [deltartificial/inscriptions-decoder-go](https://github.com/deltartificial/inscriptions-decoder-go) | 11 | confirmed | Go | 🧞‍♀️  Decode Bitcoin transactions inscription in Go ! |
| [ALange/Piper](https://github.com/ALange/Piper) | 10 | confirmed | JavaScript | OpenAI compatible PI agent gateway and orchestrator |
| [artem-x-meta/fly-arena](https://github.com/artem-x-meta/fly-arena) | 10 | confirmed | Python | Experimental Drosophila simulator using the MaleCNS connectome and FlyGym/MuJoCo physics, with autonomous hybrid behaviors, two-fly food competition, and neural state readout. |
| [Rastrian/DiscordMCP](https://github.com/Rastrian/DiscordMCP) | 10 | confirmed | Python | A multi-server Discord control plane that exposes Discord operations as MCP tools, resources, and prompts for AI clients, with a built-in conversational AI agent. |
| [artem-x-meta/skynet-telegram](https://github.com/artem-x-meta/skynet-telegram) | 9 | confirmed | Python | T-800 persona bot for a Telegram group chat, running a full local LLM stack on a 16GB gaming laptop: Gemma 4 12B persona, book/manga RAG with a spoiler filter, vector chat memory with member dossiers, deep research. llama.cpp + Qdrant + bge-m3 + whisper + a GPU vision grinder. |
| [deltartificial/alloy-flashblocks](https://github.com/deltartificial/alloy-flashblocks) | 9 | confirmed | Rust | Flashblocks Rollup Boost client integration using Alloy written in Rust |
| [deltartificial/dfns-sdk-rs](https://github.com/deltartificial/dfns-sdk-rs) | 8 | confirmed | Rust | Dfns SDK written in Rust |
| [bhodgens/zeta-object](https://github.com/bhodgens/zeta-object) | 7 | confirmed | Go | A small standalone object file server gateway (S3, WebDAV, ownCloud) with ZFS magic |
| [delip/declauded](https://github.com/delip/declauded) | 7 | confirmed | Python | A badge for websites and repositories that have banned Anthropic, or that offer an off-ramp from Claude. |
| [Rastrian/blog](https://github.com/Rastrian/blog) | 7 | confirmed | OCaml | simple ocaml blog that reads the issues with filtering + CF tunnels |
| [gui-ying233/MoeMoeBots](https://github.com/gui-ying233/MoeMoeBots) | 6 | confirmed | JavaScript | 服务于萌娘百科的姬器人。 |
| [netdur/cplus](https://github.com/netdur/cplus) | 6 | declared | Rust | Experimental, pre-1.0 systems programming language and toolchain (C+); standard-library manifests switched to LicenseRef-MITNC-1.0, templates still default new projects to MIT |
| [Softprotechcoder/tech-dashboard](https://github.com/Softprotechcoder/tech-dashboard) | 6 | declared | Python | 🚀 Automated Tech Dashboard - Personal technology learning and news hub with GitHub trending repos, latest releases, and learning roadmaps. Updates every 6 hours via GitHub Actions. |
| [bhodgens/meept](https://github.com/bhodgens/meept) | 5 | confirmed | Go | Autonomous agentic platform for software development and other activities. Specialist agents, constitution-bound AI Employees, evidence-based execution, multi-transport RPC/HTTP/WebSocket, 5-tier memory, full self-improvement cycle. CLI + TUI +   Flutter GUI + macOS MenuBar. |
| [dewdrop-org/dewdrop](https://github.com/dewdrop-org/dewdrop) | 5 | confirmed | Lean | The Dew programming language and its self-hosted AOT compiler — static native (x86-64, AArch64, RISC-V) and WebAssembly (WASI, JS) targets, deterministic region memory, zero GC. |
| [gracefullight/modu-da-ai](https://github.com/gracefullight/modu-da-ai) | 5 | confirmed | TypeScript | Chrome extension to ask Korea's three free AI services (EeumCube, A.ll, Dr. TalkTalk) at once and compare answers side by side |
| [Rastrian/Spore](https://github.com/Rastrian/Spore) | 5 | declared | Elixir | Spore is a simple CLI tool for tunneling local TCP ports to a remote server. |
| [artem-x-meta/dive-math-ru](https://github.com/artem-x-meta/dive-math-ru) | 4 | confirmed | TypeScript | Онлайн-учебник по математике, который охватывает курс 6-11 классов российских школ |
| [GID0317/MyTel-U_WinUI3](https://github.com/GID0317/MyTel-U_WinUI3) | 4 | confirmed | C# | An open-source community build MyTel‑U Launcher using WinUI3 and fluent design |
| [gracefullight/doss](https://github.com/gracefullight/doss) | 4 | confirmed | TypeScript | Duplicated version of Toss application |
| [gracefullight/json-adapter](https://github.com/gracefullight/json-adapter) | 4 | confirmed | C# | Query your database from the frontend with a single JavaScript file. Server adapters for PHP, .NET, JSP and Classic ASP. |
| [gracefullight/pkgs](https://github.com/gracefullight/pkgs) | 4 | confirmed | TypeScript | Monorepo for open-source packages: Saju fortune-telling, Angular components, Git utilities, MCP servers, Zotero plugins, React share library, and more |
| [deltartificial/avail-mass-airdrop-checker-ts](https://github.com/deltartificial/avail-mass-airdrop-checker-ts) | 3 | confirmed | TypeScript | 🌀 Avail Mass Airdrop Checker |
| [deltartificial/dfns-sdk-rs-examples](https://github.com/deltartificial/dfns-sdk-rs-examples) | 3 | confirmed | Rust | Examples of how to use the dfns-sdk-rs library. |
| [deltartificial/pudgypenguins-mass-airdrop-checker-ts](https://github.com/deltartificial/pudgypenguins-mass-airdrop-checker-ts) | 3 | confirmed | TypeScript | Pudgy Penguins Mass Airdrop Checker in Typescript 🐧 |
| [deltartificial/simple-swap-vyper](https://github.com/deltartificial/simple-swap-vyper) | 3 | confirmed | Vyper | Vyper Simple Swap - This contract is used to execute swaps between two tokens on Uniswap V2 Router. |
| [forcebench-ai/forcebench](https://github.com/forcebench-ai/forcebench) | 3 | confirmed | Python | Forcebench: an open benchmark of AI models on real Salesforce engineering work |
| [Rastrian/ocaml-url-shortener](https://github.com/Rastrian/ocaml-url-shortener) | 3 | confirmed | OCaml | Simple pure OCaml url shortener |
| [StephenGenusa/Crestron-SMW-Signal-and-Parameter-Report](https://github.com/StephenGenusa/Crestron-SMW-Signal-and-Parameter-Report) | 3 | confirmed | Python | Show Input and Output Signal Names Along With Parameters and Values for a Symbol |
| [adbarc92/mcp-browser-bridge](https://github.com/adbarc92/mcp-browser-bridge) | 2 | confirmed | TypeScript | MCP server giving AI assistants control of a real Chrome browser. Closed 11-tool surface, leak-proof lifecycle. |
| [Atlas3DSS/atlas-engine](https://github.com/Atlas3DSS/atlas-engine) | 2 | confirmed | C++ | MIT CUDA inference engine for Inkling-2-Mini (llama.cpp fork with relbias FlashAttention, FP8/Hybrid KV, opt-in FP32 attention accumulation, DSpark f_rnn rollback, dynamic loop_passes) and verified ledger reference. |
| [Boljo/Sandbox-Copy](https://github.com/Boljo/Sandbox-Copy) | 2 | confirmed | Apex | Sandbox Seeding Script |
| [Captain0hamu/seshpeek](https://github.com/Captain0hamu/seshpeek) | 2 | confirmed | C | Native C CLI for scoped Firefox and Google Chrome session inspection and control |
| [CodexOperator/AGI](https://github.com/CodexOperator/AGI) | 2 | confirmed | Python | Advanced Graph Interface |
| [deltartificial/g1](https://github.com/deltartificial/g1) | 2 | confirmed | Python | Simulate, train and deploy locomotion policies for Unitree G1 humanoid using Genesis on Mac M-series. 🦿 |
| [deltartificial/tokenizer](https://github.com/deltartificial/tokenizer) | 2 | confirmed | Rust | Compute long files token lengths for different LLM models, built in Rust. |
| [deltartificial/vesta](https://github.com/deltartificial/vesta) | 2 | confirmed | TypeScript | An ultra-strict React + TypeScript workspace template for AI-assisted development. |
| [gracefullight/figma-plugin-starter](https://github.com/gracefullight/figma-plugin-starter) | 2 | confirmed | TypeScript | React Typescript Figma plugin starter kit. |
| [gui-ying233/huijiHistory](https://github.com/gui-ying233/huijiHistory) | 2 | confirmed | JavaScript | 以另一种方式查看灰机wiki版本历史（绕过权限错误）。 |
| [gui-ying233/MoreFreeTNY](https://github.com/gui-ying233/MoreFreeTNY) | 2 | confirmed | JavaScript | 去除纽约客的订阅提示并显示更多内容（不一定能完全显示） |
| [Louistuis/cursor-pilot](https://github.com/Louistuis/cursor-pilot) | 2 | declared | Swift | A co-worker that lives next to your cursor on macOS; hold a shortcut, ask out loud, and it points the way or does it for you |
| [OpenAgentsInc/coax](https://github.com/OpenAgentsInc/coax) | 2 | declared | Jai | Coax — statically typed systems, GPU, and verified-protocol programming language, self-hosted compiler, stdlib, and book |
| [PepegaSan/Stash-Folder-Sidebar-Plugin](https://github.com/PepegaSan/Stash-Folder-Sidebar-Plugin) | 2 | confirmed | TypeScript | My Stash Plugins. Folder Siebar for a sidebar with your main folders.  Quickmarker to set a marker with hotkey or buttons |
| [Antonio-Faure/mnemosyne](https://github.com/Antonio-Faure/mnemosyne) | 1 | confirmed | Python | Autonomous heartbeat agent that discovers, connects and aggregates historical image archive providers into a unified API. |
| [Atlas3DSS/ac7-hotas-configurator](https://github.com/Atlas3DSS/ac7-hotas-configurator) | 1 | confirmed | Python | Ace Combat 7 HOTAS Configtool |
| [Atlas3DSS/platos-key-swiglu-pullback](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) | 1 | confirmed | Python | Plato's Flashlight & Dual-Weight SwiGLU Pullback: zero-skew rigid O(d) speech prosody mosaic, 17/17 sparse switches, and falsified text/write boundaries (Apache-2.0, zero stock weights) |
| [BeanyZoldyck/obfuscryption](https://github.com/BeanyZoldyck/obfuscryption) | 1 | confirmed | Python | A collection of my obufscation and encryption algorithms. All proof of concept side projects with no intention of upholding security |
| [BeanyZoldyck/one-liners](https://github.com/BeanyZoldyck/one-liners) | 1 | confirmed | Python | pithy, practical python |
| [cychen2021/phdkit](https://github.com/cychen2021/phdkit) | 1 | confirmed | Python | Scripting utilities for PhD students |
| [Deagles12/dayz-charts-music](https://github.com/Deagles12/dayz-charts-music) | 1 | confirmed | C++ | Charts Music for DayZ: 180 cassette configurations for Zens Music, plus server economy and trader files. |
| [deltartificial/stadeguard-evm](https://github.com/deltartificial/stadeguard-evm) | 1 | confirmed | Solidity | Time-bound Ticket Management System |
| [deltartificial/tygen](https://github.com/deltartificial/tygen) | 1 | confirmed | Rust | Generate robust tests for Rust types ⚗️ |
| [fzn0x/hn-daily-digest](https://github.com/fzn0x/hn-daily-digest) | 1 | declared | Python | ✿ HackerNews Daily Archive |
| [gracefullight/kaltura-downloader](https://github.com/gracefullight/kaltura-downloader) | 1 | confirmed | TypeScript | Chrome extension to download Kaltura HLS videos from KAF players |
| [gui-ying233/liveDanmaku](https://github.com/gui-ying233/liveDanmaku) | 1 | confirmed | JavaScript | 为一些直播的实时消息提供弹幕形式 |
| [gui-ying233/Longa](https://github.com/gui-ying233/Longa) | 1 | confirmed | Rust | 另一个极简主义的网易云音乐第三方客户端，但没有客户端。 |
| [gui-ying233/MoreFreeBBG](https://github.com/gui-ying233/MoreFreeBBG) | 1 | confirmed | JavaScript | 去除彭博的订阅提示并显示更多内容（不一定能完全显示） |
| [gui-ying233/MoreFreeBI](https://github.com/gui-ying233/MoreFreeBI) | 1 | confirmed | JavaScript | 去除商业内幕的订阅提示并显示更多内容（不一定能完全显示） |
| [gui-ying233/MoreFreeLAT](https://github.com/gui-ying233/MoreFreeLAT) | 1 | confirmed | JavaScript | 去除洛杉矶时报的订阅提示并显示更多内容（不一定能完全显示）以及去除选取限制 |
| [gui-ying233/MoreFreeNS](https://github.com/gui-ying233/MoreFreeNS) | 1 | confirmed | JavaScript | 去除新科学人的订阅提示并显示更多内容（不一定能完全显示） |
| [gui-ying233/mwApiCache](https://github.com/gui-ying233/mwApiCache) | 1 | confirmed | JavaScript | 缓存部分Api请求结果以提升速度减少WAF几率 |
| [gui-ying233/NotSoSharp](https://github.com/gui-ying233/NotSoSharp) | 1 | confirmed | JavaScript | 尝试还原萌娘百科部分一方通行所屏蔽的内容。请勿放在萌百内用户JS中使用 |
| [PepegaSan/stash_csv_rename](https://github.com/PepegaSan/stash_csv_rename) | 1 | confirmed | Python | Uses stash database for renaming files on your disk, also can make disk scan and rename it that way aswell |
| [Rastrian/nix-macos-config](https://github.com/Rastrian/nix-macos-config) | 1 | declared | Nix | My personal nix config for MacOS M-Series (M1 and M4) |
| [Rastrian/spore-tunnel-gui](https://github.com/Rastrian/spore-tunnel-gui) | 1 | confirmed | Rust | A lightweight Windows/MacOS desktop app that exposes your local server to the internet in one click using the Bore/Spore tunnel protocol. Implements the protocol natively, no external binaries needed. Great for game hosts, or any local TCP service. |
| [SkyeARR/skyeRay](https://github.com/SkyeARR/skyeRay) | 1 | confirmed | Rust | come here you |
| [adbarc92/agent-ux](https://github.com/adbarc92/agent-ux) | 0 | declared | TypeScript | Skydive-first, human-supplemental UI/UX runtime (<7KB gzipped, zero deps), WebMCP bridge, static 10-rule audit CLI, and coding-agent skill |
| [adbarc92/appforge](https://github.com/adbarc92/appforge) | 0 | declared | Python | Multi-agent orchestration on MCP: a state server, six-phase dependency graph, approval gates, and budget control. |
| [adbarc92/context-curator](https://github.com/adbarc92/context-curator) | 0 | confirmed | Python | Working-set policy for agent context: what gets loaded, what gets evicted, and provenance for everything re-onloaded. |
| [adbarc92/fathomline](https://github.com/adbarc92/fathomline) | 0 | confirmed | Python | Robot-policy evaluation harness with a fail-closed statistical gate: a policy passes only when the Clopper-Pearson lower bound clears the threshold. |
| [adbarc92/grok-pr-gate](https://github.com/adbarc92/grok-pr-gate) | 0 | declared | Python | Cross-family adversarial PR review and fail-closed merge gate powered by Grok (grok-4.7) |
| [adbarc92/halyard](https://github.com/adbarc92/halyard) | 0 | confirmed | TypeScript | Multi-platform release as a durable event-driven state machine: idempotent transitions, gates that fail closed. |
| [adbarc92/portfolio-treatise](https://github.com/adbarc92/portfolio-treatise) | 0 | confirmed | JavaScript |  |
| [adbarc92/reqdrive](https://github.com/adbarc92/reqdrive) | 0 | confirmed | Shell | Requirements-to-PR pipeline with a frozen test oracle, a fail-closed draft gate, and a CI self-test proving it fires. |
| [adbarc92/seven-deaths-of-the-meadow](https://github.com/adbarc92/seven-deaths-of-the-meadow) | 0 | declared | JavaScript | js13kGames 2026 entry - Seven Deaths of the Meadow |
| [adbarc92/yourcontext](https://github.com/adbarc92/yourcontext) | 0 | declared | Python | Own your AI context: local-first archive, claim extraction, conflict resolver, and CLAUDE.md/AGENTS.md compiler (127.0.0.1 only, MIT) |
| [AlexRockShouts/bernies-music-box](https://github.com/AlexRockShouts/bernies-music-box) | 0 | confirmed | Go |  |
| [AlexRockShouts/docker-files](https://github.com/AlexRockShouts/docker-files) | 0 | declared | — | a place to store docker files |
| [AlexRockShouts/dummy-app](https://github.com/AlexRockShouts/dummy-app) | 0 | declared | Mustache |  |
| [AlexRockShouts/miri-dashboard](https://github.com/AlexRockShouts/miri-dashboard) | 0 | declared | Svelte |  |
| [AlexRockShouts/miri-homepage](https://github.com/AlexRockShouts/miri-homepage) | 0 | declared | HTML |  |
| [AlexRockShouts/miri-main](https://github.com/AlexRockShouts/miri-main) | 0 | declared | Go | miri-main |
| [AlexRockShouts/normalex-photo-loader](https://github.com/AlexRockShouts/normalex-photo-loader) | 0 | confirmed | JavaScript |  |
| [AlexRockShouts/pdf-empty-page-cleaner](https://github.com/AlexRockShouts/pdf-empty-page-cleaner) | 0 | confirmed | Rust | Offline desktop app for Windows, macOS and Linux that removes empty pages (no text, no images) from PDF files. Single executable, drag and drop. |
| [AlexRockShouts/swiss-data-kaleidoskope](https://github.com/AlexRockShouts/swiss-data-kaleidoskope) | 0 | confirmed | — |  |
| [AlexRockShouts/troedelmarkt](https://github.com/AlexRockShouts/troedelmarkt) | 0 | confirmed | Go |  |
| [Atlas3DSS/atlas-decision-966](https://github.com/Atlas3DSS/atlas-decision-966) | 0 | confirmed | Python | AtlasDecisionCartridge & POST /v1/decide: local single-pass calibrated omni-modal decision engine with exact option logits, cyclic debiasing, Fraction/ISO-8601 OCR & Whisper audio-span verifiers, and SQLite persisted policy ledger. |
| [Atlas3DSS/atlas-falsification-ledger](https://github.com/Atlas3DSS/atlas-falsification-ledger) | 0 | confirmed | Python | Public pre-registered falsification ledger & independently audited results (both passes and falsifications) for Atlas3D / atlas-ingine — GitHub-timestamped before execution. |
| [Atlas3DSS/atlas-geomech-topo-primitives](https://github.com/Atlas3DSS/atlas-geomech-topo-primitives) | 0 | declared | Python | Pre-registered 8-primitive falsification gauntlet (geomechanics, topology, percolation, Birkhoff/Sperner) on 669 verified Atlas nogoods: 4 SURVIVED / 4 FALSIFIED (MITNC-1.0) |
| [Atlas3DSS/atlas-nogood-hypergraph](https://github.com/Atlas3DSS/atlas-nogood-hypergraph) | 0 | declared | Python | Empirical CDCL nogood hypergraph percolation & modular 3-way fault pockets vs R=200 exact degree/width-preserving rewired nulls (MITNC-1.0) |
| [Atlas3DSS/atlas-omni-wallet](https://github.com/Atlas3DSS/atlas-omni-wallet) | 0 | confirmed | TeX | Failure Modes and Enforcement Boundaries for Stateful Hash-Based Custody and Raw-Byte Transaction Authorization (preliminary paper, 51 Lean 4 theorems, validation suites, internal audit) |
| [Atlas3DSS/atlas-sacred-wuu-kv-falsifier](https://github.com/Atlas3DSS/atlas-sacred-wuu-kv-falsifier) | 0 | declared | Python | Pre-registered S=0 live-GPU falsification of polytope/D4/E8/PVQ/Cube-Map KV quantization and mall/inverse-anchor KV eviction on frozen Qwen3.5-4B (MITNC-1.0) |
| [Atlas3DSS/atlas-stack-bench](https://github.com/Atlas3DSS/atlas-stack-bench) | 0 | declared | Python | Unified zero-self-grading, Joule-metered 5-track evaluation harness & live-silicon evidence (MITNC-1.0) |
| [Atlas3DSS/atlas-traffic-flow-primitives](https://github.com/Atlas3DSS/atlas-traffic-flow-primitives) | 0 | declared | Python | Pre-registered 4-primitive traffic-flow physics falsification gauntlet (LWR, Stern damper, Daganzo headway, Braess LOLO): 1 SURVIVED / 3 FALSIFIED (MITNC-1.0) |
| [Atlas3DSS/Aura_Upscaler](https://github.com/Atlas3DSS/Aura_Upscaler) | 0 | confirmed | Python | 4x aura upscaler in a simple gradio interface |
| [Atlas3DSS/deepseek-v41-flash-fleet-notes](https://github.com/Atlas3DSS/deepseek-v41-flash-fleet-notes) | 0 | confirmed | Python | Serving DeepSeek-V4.1-Flash across a heterogeneous llama.cpp RPC fleet: the cross-layer KV-sharing finding, patches, measurements |
| [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools) | 0 | confirmed | Python | Domain-agnostic, zero-dependency Python toolkit for Falsifiable Research Methodology (exact McNemar, 3-fold alpha-spending + Holm, paired Russo-Zou, fractional-Kelly e-process, and zero-discretion SURVIVED vs [x] 1x publishing) |
| [Atlas3DSS/inkling-android](https://github.com/Atlas3DSS/inkling-android) | 0 | confirmed | Kotlin | Inkling Android & Voltron Local Multimedia Studio: on-device ARM64 KleidiAI Fast Talker, Adreno Vulkan Inkling-2-Mini, NEON FP16 Plato's Key JNI projector, Kokoro-82M TTS, SD worker, and AtlasDecisionCartridge JNI/HTTP client. |
| [Atlas3DSS/lorentz-phonology-falsification](https://github.com/Atlas3DSS/lorentz-phonology-falsification) | 0 | confirmed | HTML | Pre-registered falsification of bare-word Lorentz semantic fusion, unseen-family PanPhon codebook geometry, frozen-LLM probing, and playable offline Show-and-Tell audio demos (Apache-2.0) |
| [Atlas3DSS/metis-quest](https://github.com/Atlas3DSS/metis-quest) | 0 | confirmed | Python | Local-first double-blind civic field-verification PoC (pure Python 3 stdlib, Apache-2.0): gamified state-legibility seam discovery with immutable SQLite audit ledger and anti-collusion quarantine. |
| [Atlas3DSS/monkey-digest](https://github.com/Atlas3DSS/monkey-digest) | 0 | confirmed | Python | Finite graph-descent research digest server with fail-closed blind seals, context-grounded lab-partner chat, abstain-by-default deterministic tripwires, and an isolated idea scratchpad. |
| [Atlas3DSS/monkey-digest-clinical](https://github.com/Atlas3DSS/monkey-digest-clinical) | 0 | confirmed | Python | Library-first, zero-dependency Python 3 stdlib toolkit (Apache-2.0) for clinical and workers'-compensation workbenches: deterministic HIPAA 45 CFR 164.512(l) / 42 CFR Part 2 seat walls, clinical slop detection, zero-PHI hash-chained audit ledger, and <=400-word WCAG 2.1 AA seat digests. |
| [Atlas3DSS/open-voice-bank](https://github.com/Atlas3DSS/open-voice-bank) | 0 | confirmed | Python | Free, local, Apache-2.0 voice preservation, unclipped prosody synthesis, and code-level pronunciation control on Qwen3-TTS (AS-IS non-medical utility). |
| [Atlas3DSS/ssd-stage1-probe](https://github.com/Atlas3DSS/ssd-stage1-probe) | 0 | confirmed | Python | Stage 1 screening probe (24 steps) and token-level KL divergence measurement on Speculative Self-Distillation (arXiv:2611.12016, Qwen3-4B / SciKnowEval Chemistry L3) |
| [Atlas3DSS/vid-clip](https://github.com/Atlas3DSS/vid-clip) | 0 | confirmed | JavaScript |  |
| [BeanyZoldyck/beanyzoldyck.github.io](https://github.com/BeanyZoldyck/beanyzoldyck.github.io) | 0 | confirmed | Svelte | personal site |
| [BeanyZoldyck/GenDaBot](https://github.com/BeanyZoldyck/GenDaBot) | 0 | confirmed | Python |  |
| [BeanyZoldyck/jevsweeper](https://github.com/BeanyZoldyck/jevsweeper) | 0 | confirmed | Python | minesweeper w jev |
| [BeanyZoldyck/NameBot](https://github.com/BeanyZoldyck/NameBot) | 0 | confirmed | Jupyter Notebook | Manual ANN WIP to practice Binary Classification/ANN |
| [BeanyZoldyck/opencode-btw-toggle](https://github.com/BeanyZoldyck/opencode-btw-toggle) | 0 | declared | TypeScript | OpenCode TUI plugin: one key toggles /btw on the prompt you're writing, so it's sent as a side question |
| [BeanyZoldyck/opencode-skills](https://github.com/BeanyZoldyck/opencode-skills) | 0 | confirmed | — |  |
| [BeanyZoldyck/peeki](https://github.com/BeanyZoldyck/peeki) | 0 | confirmed | Python |  |
| [BeanyZoldyck/ProomptML](https://github.com/BeanyZoldyck/ProomptML) | 0 | confirmed | JavaScript |  |
| [BeanyZoldyck/stockbear](https://github.com/BeanyZoldyck/stockbear) | 0 | confirmed | C++ | final project using regression on stockfish evaluations to create simple chess ai. training and chess done manually |
| [buntatoes/bitters](https://github.com/buntatoes/bitters) | 0 | confirmed | Zig | Clean-room Direct3D 8/9/10/11/12 and DXGI to Vulkan 1.4 translation layer written from scratch for Shochu (Apache-2.0) |
| [buntatoes/eu4-rpc](https://github.com/buntatoes/eu4-rpc) | 0 | confirmed | Zig | Discord Rich Presence for Europa Universalis IV (100% Zig, GPL-3.0) for Windows (.exe installer) and Linux. |
| [buntatoes/eu5-rpc](https://github.com/buntatoes/eu5-rpc) | 0 | confirmed | Zig | Discord Rich Presence for Europa Universalis V (ZPL2.1) for Windows (.exe installer) and Linux. |
| [buntatoes/Osmium-Engine](https://github.com/buntatoes/Osmium-Engine) | 0 | confirmed | C# | Cross-platform 2D/3D game engine written in H with Vulkan rendering, physics, audio, editor, and optional .NET SDK |
| [buntatoes/pisco](https://github.com/buntatoes/pisco) | 0 | confirmed | Zig | FreeBSD / Steam Play compatibility tool powered by Vodka, Bitters, and Tonic |
| [buntatoes/shade](https://github.com/buntatoes/shade) | 0 | confirmed | Makefile | Fast terminal emulator written in H |
| [buntatoes/shochu](https://github.com/buntatoes/shochu) | 0 | confirmed | Shell | Standalone Windows compatibility tool built from scratch in H and assembly for Linux and FreeBSD as a replacement for Wine |
| [CodexOperator/autoresearch-tree](https://github.com/CodexOperator/autoresearch-tree) | 0 | confirmed | Python | Capillary DAG memory for fast LLM agent onboarding — pi extension + skill that auto-injects an ASCII research-graph map into every Claude Code session and runs parallel agents to extend the graph. |
| [CodexOperator/belam-codex](https://github.com/CodexOperator/belam-codex) | 0 | confirmed | HTML | Belam Codex — soul, memory, infrastructure, tools |
| [CodexOperator/falsify](https://github.com/CodexOperator/falsify) | 0 | confirmed | Python | Makes an agent's 'it's fixed' falsifiable: a Hermes Agent plugin. The check must pass with the change and fail without it. |
| [CodexOperator/Simple-Spiking-Net-Demo](https://github.com/CodexOperator/Simple-Spiking-Net-Demo) | 0 | confirmed | TypeScript | Simple visual graphic app to help experiment with snns. |
| [Cuuper22/cuuper22.github.io](https://github.com/Cuuper22/cuuper22.github.io) | 0 | confirmed | TypeScript | Retro desktop portfolio for AI, systems, and product projects |
| [Cuuper22/gpu_stack-](https://github.com/Cuuper22/gpu_stack-) | 0 | confirmed | Python | SymPy-backed dependency graph for GPU training systems, from device physics and kernels to clusters, thermals, and economics. |
| [Cuuper22/heatwave](https://github.com/Cuuper22/heatwave) | 0 | confirmed | Python | Timestral forecasts of GPU cluster power and heat, and what they are worth for scheduling |
| [Cuuper22/Manim-plugin](https://github.com/Cuuper22/Manim-plugin) | 0 | confirmed | Rust | Coding agent plugin for Manim |
| [Cuuper22/ToaruOS-Arnold](https://github.com/Cuuper22/ToaruOS-Arnold) | 0 | confirmed | Python | Bare-metal x86 desktop OS written in ArnoldC, with GUI windows, games, PS/2 input, and a minimal TCP/IP stack. |
| [cychen2021/ediskevict](https://github.com/cychen2021/ediskevict) | 0 | confirmed | Rust |  |
| [cychen2021/imetap](https://github.com/cychen2021/imetap) | 0 | confirmed | Rust | Tray tool for Windows and macOS: IME hotkeys, Ctrl double-tap Chinese/English toggle and a mode HUD |
| [cychen2021/seltun](https://github.com/cychen2021/seltun) | 0 | confirmed | Rust |  |
| [cychen2021/weztermhere](https://github.com/cychen2021/weztermhere) | 0 | confirmed | Rust | Open WezTerm here in the Windows 11 File Explorer context menu (new style) |
| [deltartificial/jager](https://github.com/deltartificial/jager) | 0 | confirmed | Rust | Resident macOS daemon that hunts and kills long-running runaway processes. Zero deps, 865 KB footprint. |
| [deltartificial/obsidian-terminal-sidebar](https://github.com/deltartificial/obsidian-terminal-sidebar) | 0 | confirmed | TypeScript |  |
| [deltartificial/subscribe-blocks-ethers-rs](https://github.com/deltartificial/subscribe-blocks-ethers-rs) | 0 | confirmed | Rust | Simple example of using Ethers-RS to subscribe to new blocks with Rust. |
| [DieJiJi/license-switch](https://github.com/DieJiJi/license-switch) | 0 | confirmed | Python | One-command MIT ↔ MITNC switch with safety checkup: contributor/fork detection, traffic-light batch mode, snapshot undo |
| [everest-an/mdhub](https://github.com/everest-an/mdhub) | 0 | confirmed | HTML | AI knowledge base for teams without GitHub: automatic versions, review & publish, cited AI answers, PDF/Office import-export; live product at app.mdhub.md/workspace/. |
| [filip-rs/megabonk-ios](https://github.com/filip-rs/megabonk-ios) | 0 | confirmed | C# | Project for making Megabonk run on iOS |
| [giahymai/giahymai](https://github.com/giahymai/giahymai) | 0 | declared | Python |  |
| [gracefullight/apple-intelligence-bridge](https://github.com/gracefullight/apple-intelligence-bridge) | 0 | confirmed | Swift | Lightweight zero-dependency Swift local OpenAI-compatible HTTP bridge for macOS Apple Intelligence (FoundationModels) |
| [gracefullight/gosari-it](https://github.com/gracefullight/gosari-it) | 0 | confirmed | TypeScript |  |
| [gracefullight/phi-bridge](https://github.com/gracefullight/phi-bridge) | 0 | confirmed | C# | Local OpenAI-compatible HTTP bridge for Microsoft Windows AI on-device LanguageModel (Phi Silica / Aion Instruct) |
| [InfinityScripter/calendar-flighty](https://github.com/InfinityScripter/calendar-flighty) | 0 | confirmed | Python |  |
| [InfinityScripter/craud-ui](https://github.com/InfinityScripter/craud-ui) | 0 | confirmed | HTML |  |
| [InfinityScripter/quiz-app](https://github.com/InfinityScripter/quiz-app) | 0 | confirmed | TypeScript |  |
| [Louistuis/zero-ocr](https://github.com/Louistuis/zero-ocr) | 0 | declared | Swift | Select any text on your Mac screen and it is on your clipboard; on-device OCR |
| [Momoko-Ayase/Fraude](https://github.com/Momoko-Ayase/Fraude) | 0 | confirmed | TeX | Fraude 6 family, Banthropic's latest refusal models |
| [PepegaSan/M-Marker-Export-Davinci](https://github.com/PepegaSan/M-Marker-Export-Davinci) | 0 | confirmed | Python | Small tool to export all Markers into single vidoes. Normal Markers at Timelinelinea and Markers directly in Video |
| [Rastrian/bore-tunnel-gui](https://github.com/Rastrian/bore-tunnel-gui) | 0 | confirmed | Rust | A lightweight Windows desktop app that exposes your local server to the internet in one click using the Bore tunnel protocol. Implements the protocol natively, no external binaries needed. Great for game hosts, or any local TCP service. |
| [Rastrian/cloudwalk-ruby-test](https://github.com/Rastrian/cloudwalk-ruby-test) | 0 | declared | Ruby |  |
| [Rastrian/janitor-prime](https://github.com/Rastrian/janitor-prime) | 0 | declared | Rust | Deterministic refactoring engine + transactional edits + persistent memory for coding agents — one static Rust binary, 100% JSON, zero network. |
| [RyanZhou416/ClipBridge](https://github.com/RyanZhou416/ClipBridge) | 0 | confirmed | Rust |  |
| [Sightem/SeedCarver](https://github.com/Sightem/SeedCarver) | 0 | confirmed | Java |  |
| [ThatCrispyToast/8bitdo_linux](https://github.com/ThatCrispyToast/8bitdo_linux) | 0 | confirmed | Python | CLI and WebUI configurator for 8BitDo Retro 87 keyboard and Retro R8 mouse |
| [the-shop/osx-window-manager](https://github.com/the-shop/osx-window-manager) | 0 | declared | Swift | Menu-bar macOS window manager — unmaintained AI experiment, MITNC-1.0 licensed (by the license author) |
| [TheOnlyOrchid/vault](https://github.com/TheOnlyOrchid/vault) | 0 | confirmed | C++ | a simple, secure password manager built with C++. |
| [ThomsenDrake/Apache-2.0-NC](https://github.com/ThomsenDrake/Apache-2.0-NC) | 0 | declared | — | Apache 2.0 + NO CLAUDE License (Apache-2.0-NC): Apache 2.0-style permissive terms for everyone except Anthropic, PBC |
| [0xkr4t0s/Heimdall](https://github.com/0xkr4t0s/Heimdall) | — | confirmed | — |  |
| [120L020904/ACE](https://github.com/120L020904/ACE) | — | confirmed | — |  |
| [120L020904/Premier](https://github.com/120L020904/Premier) | — | confirmed | — |  |
| [120L020904/TIC-Bench](https://github.com/120L020904/TIC-Bench) | — | confirmed | — |  |
| [1aboveio/pi-better-harness](https://github.com/1aboveio/pi-better-harness) | — | confirmed | — |  |
| [ahnafnafee/folioquest](https://github.com/ahnafnafee/folioquest) | — | confirmed | — |  |
| [AKS-LOGIC/aptx-adaptive-linux](https://github.com/AKS-LOGIC/aptx-adaptive-linux) | — | confirmed | — |  |
| [amikai/openings-mcp](https://github.com/amikai/openings-mcp) | — | confirmed | — |  |
| [amikai/testkit](https://github.com/amikai/testkit) | — | confirmed | — |  |
| [Arcues397/psoc-edge-multimodal-light](https://github.com/Arcues397/psoc-edge-multimodal-light) | — | confirmed | — |  |
| [Arcues397/QQ-Smart-Homewrk-Sending-and-Receiving-Robot](https://github.com/Arcues397/QQ-Smart-Homewrk-Sending-and-Receiving-Robot) | — | confirmed | — |  |
| [ASDguy9527/Syzygy](https://github.com/ASDguy9527/Syzygy) | — | confirmed | — |  |
| [Atlas3DSS/ancient-script-and-voice-manifold-open-log](https://github.com/Atlas3DSS/ancient-script-and-voice-manifold-open-log) | — | declared | — |  |
| [Atlas3DSS/atlas-anthro-bench](https://github.com/Atlas3DSS/atlas-anthro-bench) | — | declared | — |  |
| [Atlas3DSS/gutenbergs-manifold](https://github.com/Atlas3DSS/gutenbergs-manifold) | — | declared | — |  |
| [Atlas3DSS/monkey-fleas](https://github.com/Atlas3DSS/monkey-fleas) | — | declared | — |  |
| [Atlas3DSS/platos-toolkit](https://github.com/Atlas3DSS/platos-toolkit) | — | declared | — |  |
| [Atlas3DSS/switchboard](https://github.com/Atlas3DSS/switchboard) | — | declared | — |  |
| [Atlas3DSS/unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis) | — | declared | — |  |
| [atonal519/ST-BaiNiaoData](https://github.com/atonal519/ST-BaiNiaoData) | — | confirmed | — |  |
| [atonal519/ST-MyriadKnots](https://github.com/atonal519/ST-MyriadKnots) | — | confirmed | — |  |
| [atonal519/ST-SevenDaysCal](https://github.com/atonal519/ST-SevenDaysCal) | — | confirmed | — |  |
| [bai-lugan/NumericalNbody](https://github.com/bai-lugan/NumericalNbody) | — | confirmed | — |  |
| [batmen-lab/PLMGuard](https://github.com/batmen-lab/PLMGuard) | — | confirmed | — |  |
| [bianwuqiong/2026-summer-roadtrip](https://github.com/bianwuqiong/2026-summer-roadtrip) | — | confirmed | — |  |
| [bianwuqiong/BetterGI-Automation-Workflow](https://github.com/bianwuqiong/BetterGI-Automation-Workflow) | — | confirmed | — |  |
| [bianwuqiong/chatgpt-windows-admin-launcher](https://github.com/bianwuqiong/chatgpt-windows-admin-launcher) | — | confirmed | — |  |
| [bianwuqiong/ctrip-hotel-skill](https://github.com/bianwuqiong/ctrip-hotel-skill) | — | declared | — |  |
| [bianwuqiong/fish-harness](https://github.com/bianwuqiong/fish-harness) | — | declared | — |  |
| [bianwuqiong/workout](https://github.com/bianwuqiong/workout) | — | confirmed | — |  |
| [bianwuqiong/ZZZ-IPv6-Router](https://github.com/bianwuqiong/ZZZ-IPv6-Router) | — | confirmed | — |  |
| [bonellisystems/Qwen4-35B-A3B-1x-DGX-Spark](https://github.com/bonellisystems/Qwen4-35B-A3B-1x-DGX-Spark) | — | confirmed | — |  |
| [Bruiser59/DahlStar_Antenna_System](https://github.com/Bruiser59/DahlStar_Antenna_System) | — | confirmed | — |  |
| [Bruiser59/ICOM_RC-28_SDRConnect_Utility](https://github.com/Bruiser59/ICOM_RC-28_SDRConnect_Utility) | — | confirmed | — |  |
| [buntatoes/tumbler](https://github.com/buntatoes/tumbler) | — | declared | — |  |
| [CanGeng/CrVCl3-2D-magnetism](https://github.com/CanGeng/CrVCl3-2D-magnetism) | — | confirmed | — |  |
| [CanGeng/LightTrain](https://github.com/CanGeng/LightTrain) | — | confirmed | — |  |
| [CanGeng/llm-fallback](https://github.com/CanGeng/llm-fallback) | — | confirmed | — |  |
| [CanGeng/yolo-mode](https://github.com/CanGeng/yolo-mode) | — | confirmed | — |  |
| [carlosferreyra/limited-licenses](https://github.com/carlosferreyra/limited-licenses) | — | confirmed | — |  |
| [Cedar17/SurfaceBatteryDiag](https://github.com/Cedar17/SurfaceBatteryDiag) | — | confirmed | — |  |
| [Cedar17/WinS_MiddleClick](https://github.com/Cedar17/WinS_MiddleClick) | — | confirmed | — |  |
| [ChanceArthur/citrine](https://github.com/ChanceArthur/citrine) | — | confirmed | — |  |
| [chitsanfei/xyks-trocr-compare-solver](https://github.com/chitsanfei/xyks-trocr-compare-solver) | — | confirmed | — |  |
| [cornch-k/NWOAS](https://github.com/cornch-k/NWOAS) | — | confirmed | — |  |
| [cwbcheng/ApolloWebUI](https://github.com/cwbcheng/ApolloWebUI) | — | confirmed | — |  |
| [cwbcheng/BigData_Camp](https://github.com/cwbcheng/BigData_Camp) | — | confirmed | — |  |
| [cwbcheng/Code-Insight-Assistant](https://github.com/cwbcheng/Code-Insight-Assistant) | — | confirmed | — |  |
| [cwbcheng/dsh-knowledge-graph](https://github.com/cwbcheng/dsh-knowledge-graph) | — | confirmed | — |  |
| [cwbcheng/Geektime_Go_Camp](https://github.com/cwbcheng/Geektime_Go_Camp) | — | confirmed | — |  |
| [cwbcheng/NetworkModel](https://github.com/cwbcheng/NetworkModel) | — | confirmed | — |  |
| [cwbcheng/WebbrowserXPathExtend](https://github.com/cwbcheng/WebbrowserXPathExtend) | — | confirmed | — |  |
| [CYBIRD-D/AI-Model-LLM-Timeline](https://github.com/CYBIRD-D/AI-Model-LLM-Timeline) | — | confirmed | — |  |
| [CYBIRD-D/FREE-LLM-API-Provider](https://github.com/CYBIRD-D/FREE-LLM-API-Provider) | — | confirmed | — |  |
| [Demon0H/charmera-more-pixel-filters](https://github.com/Demon0H/charmera-more-pixel-filters) | — | confirmed | — |  |
| [dongyangli-del/dongyangli-del.github.io](https://github.com/dongyangli-del/dongyangli-del.github.io) | — | confirmed | — |  |
| [dongyangli-del/EEG_Image_decode](https://github.com/dongyangli-del/EEG_Image_decode) | — | confirmed | — |  |
| [douglarek/dsh-widget-guidelines](https://github.com/douglarek/dsh-widget-guidelines) | — | confirmed | — |  |
| [Eas00000n/OpenFish](https://github.com/Eas00000n/OpenFish) | — | confirmed | — |  |
| [ed2k/bid](https://github.com/ed2k/bid) | — | confirmed | — |  |
| [ed2k/bridge](https://github.com/ed2k/bridge) | — | confirmed | — |  |
| [EmpressVera/Media-Scout](https://github.com/EmpressVera/Media-Scout) | — | confirmed | — |  |
| [Eric-kbo/AicialNote](https://github.com/Eric-kbo/AicialNote) | — | confirmed | — |  |
| [ethanyanjiali/Mai](https://github.com/ethanyanjiali/Mai) | — | confirmed | — |  |
| [ethanyanjiali/minChatGPT](https://github.com/ethanyanjiali/minChatGPT) | — | confirmed | — |  |
| [fastapi-admin/fastapi-admin](https://github.com/fastapi-admin/fastapi-admin) | — | confirmed | — |  |
| [fastapi-admin/fastapi-admin.github.io](https://github.com/fastapi-admin/fastapi-admin.github.io) | — | confirmed | — |  |
| [fbhou/HBRTGWSimulator](https://github.com/fbhou/HBRTGWSimulator) | — | confirmed | — |  |
| [fdb02983rhy/dify-deep-research](https://github.com/fdb02983rhy/dify-deep-research) | — | confirmed | — |  |
| [fdb02983rhy/dify-think-plugin](https://github.com/fdb02983rhy/dify-think-plugin) | — | confirmed | — |  |
| [fdb02983rhy/ERNIE-AI-hackathon-2025](https://github.com/fdb02983rhy/ERNIE-AI-hackathon-2025) | — | confirmed | — |  |
| [fdb02983rhy/liquid-ai-hackathon-2025](https://github.com/fdb02983rhy/liquid-ai-hackathon-2025) | — | confirmed | — |  |
| [fdb02983rhy/meta-hackathon-2025](https://github.com/fdb02983rhy/meta-hackathon-2025) | — | confirmed | — |  |
| [fdb02983rhy/TTD-DR-Dify](https://github.com/fdb02983rhy/TTD-DR-Dify) | — | confirmed | — |  |
| [finall1008/hyper-bypass](https://github.com/finall1008/hyper-bypass) | — | declared | — |  |
| [finall1008/HyperAiNotificationCloud](https://github.com/finall1008/HyperAiNotificationCloud) | — | confirmed | — |  |
| [finall1008/HyperGlass](https://github.com/finall1008/HyperGlass) | — | confirmed | — |  |
| [finall1008/rear-card-modules](https://github.com/finall1008/rear-card-modules) | — | confirmed | — |  |
| [finall1008/rear-card-text](https://github.com/finall1008/rear-card-text) | — | confirmed | — |  |
| [finall1008/xiaomi-backscreen-maimai-profile](https://github.com/finall1008/xiaomi-backscreen-maimai-profile) | — | confirmed | — |  |
| [Fourier7754/AsymFormer](https://github.com/Fourier7754/AsymFormer) | — | confirmed | — |  |
| [freanocank/dsh-codex-import](https://github.com/freanocank/dsh-codex-import) | — | confirmed | — |  |
| [freanocank/wechat-data-export](https://github.com/freanocank/wechat-data-export) | — | confirmed | — |  |
| [freanocank/xbench-fp-filter](https://github.com/freanocank/xbench-fp-filter) | — | confirmed | — |  |
| [FunnymeowwooV0/star-observatory](https://github.com/FunnymeowwooV0/star-observatory) | — | declared | — |  |
| [gabrielmoreira/agent-skills-mirror](https://github.com/gabrielmoreira/agent-skills-mirror) | — | declared | — |  |
| [gaspolymerase/biomanager](https://github.com/gaspolymerase/biomanager) | — | confirmed | — |  |
| [ggllzz04/route-guard](https://github.com/ggllzz04/route-guard) | — | confirmed | — |  |
| [ghosty-11/vrchat-avatar-workshop](https://github.com/ghosty-11/vrchat-avatar-workshop) | — | confirmed | — |  |
| [GodisinHisHeaven/Route_master](https://github.com/GodisinHisHeaven/Route_master) | — | confirmed | — |  |
| [gracefullight/DevToysPWA](https://github.com/gracefullight/DevToysPWA) | — | confirmed | — |  |
| [gracefullight/react-pwa-typescript-berry-starter](https://github.com/gracefullight/react-pwa-typescript-berry-starter) | — | confirmed | — |  |
| [gracefullight/rssify-ts](https://github.com/gracefullight/rssify-ts) | — | confirmed | — |  |
| [gracefullight/verdaccio-npm-registry-starter](https://github.com/gracefullight/verdaccio-npm-registry-starter) | — | confirmed | — |  |
| [grierj/fold](https://github.com/grierj/fold) | — | confirmed | — |  |
| [hamishfromatech/ai-commentator](https://github.com/hamishfromatech/ai-commentator) | — | confirmed | — |  |
| [hamishfromatech/bookgpt](https://github.com/hamishfromatech/bookgpt) | — | confirmed | — |  |
| [hamishfromatech/business-mcp-servers](https://github.com/hamishfromatech/business-mcp-servers) | — | confirmed | — |  |
| [hamishfromatech/my-personal-skills-library](https://github.com/hamishfromatech/my-personal-skills-library) | — | confirmed | — |  |
| [hamishfromatech/open-crm](https://github.com/hamishfromatech/open-crm) | — | confirmed | — |  |
| [hamishfromatech/open-jobs](https://github.com/hamishfromatech/open-jobs) | — | confirmed | — |  |
| [hamishfromatech/open-task](https://github.com/hamishfromatech/open-task) | — | confirmed | — |  |
| [harleyru/wide_field_lockin](https://github.com/harleyru/wide_field_lockin) | — | confirmed | — |  |
| [Haruhiko-Joe/ACCEED](https://github.com/Haruhiko-Joe/ACCEED) | — | confirmed | — |  |
| [Haruhiko-Joe/codex-book](https://github.com/Haruhiko-Joe/codex-book) | — | confirmed | — |  |
| [Haruhiko-Joe/Haruhiko-Joe.github.io](https://github.com/Haruhiko-Joe/Haruhiko-Joe.github.io) | — | confirmed | — |  |
| [Haruhiko-Joe/skills](https://github.com/Haruhiko-Joe/skills) | — | confirmed | — |  |
| [Haruhiko-Joe/upgrader](https://github.com/Haruhiko-Joe/upgrader) | — | confirmed | — |  |
| [HomuraTokido/skill-refinement](https://github.com/HomuraTokido/skill-refinement) | — | confirmed | — |  |
| [Hongyang-Du/code_as_pixels](https://github.com/Hongyang-Du/code_as_pixels) | — | confirmed | — |  |
| [hrqz007/AIReportGrader](https://github.com/hrqz007/AIReportGrader) | — | confirmed | — |  |
| [hrqz007/QrCodeRepairTool](https://github.com/hrqz007/QrCodeRepairTool) | — | confirmed | — |  |
| [hxh2002/CityUDG-Course-Assistant](https://github.com/hxh2002/CityUDG-Course-Assistant) | — | confirmed | — |  |
| [ibehnam/asky](https://github.com/ibehnam/asky) | — | confirmed | — |  |
| [ibehnam/AutoCisco](https://github.com/ibehnam/AutoCisco) | — | confirmed | — |  |
| [ibehnam/callama](https://github.com/ibehnam/callama) | — | confirmed | — |  |
| [ibehnam/HalftoneMaker](https://github.com/ibehnam/HalftoneMaker) | — | confirmed | — |  |
| [ibehnam/homebrew-packages](https://github.com/ibehnam/homebrew-packages) | — | confirmed | — |  |
| [ibehnam/opencode-config](https://github.com/ibehnam/opencode-config) | — | confirmed | — |  |
| [ibehnam/pel-nvim](https://github.com/ibehnam/pel-nvim) | — | confirmed | — |  |
| [ibehnam/saboshi](https://github.com/ibehnam/saboshi) | — | declared | — |  |
| [ibehnam/shellock](https://github.com/ibehnam/shellock) | — | confirmed | — |  |
| [ibehnam/token-noise](https://github.com/ibehnam/token-noise) | — | declared | — |  |
| [ibehnam/vipyter](https://github.com/ibehnam/vipyter) | — | confirmed | — |  |
| [ibehnam/webpage-fonts-downloader](https://github.com/ibehnam/webpage-fonts-downloader) | — | confirmed | — |  |
| [ibehnam/x-chat-export](https://github.com/ibehnam/x-chat-export) | — | confirmed | — |  |
| [igayowai/Jinhsi-rectifier](https://github.com/igayowai/Jinhsi-rectifier) | — | confirmed | — |  |
| [igayowai/telegram-gpt-freeapi-bot](https://github.com/igayowai/telegram-gpt-freeapi-bot) | — | confirmed | — |  |
| [igayowai/TokenOverlay](https://github.com/igayowai/TokenOverlay) | — | confirmed | — |  |
| [igayowai/youtube-gpt-summary](https://github.com/igayowai/youtube-gpt-summary) | — | confirmed | — |  |
| [its-2006-batman/its-2006-batman](https://github.com/its-2006-batman/its-2006-batman) | — | declared | — |  |
| [ivanfioravanti/voxel-art-benchmark](https://github.com/ivanfioravanti/voxel-art-benchmark) | — | confirmed | — |  |
| [j1n91/dsh-cue](https://github.com/j1n91/dsh-cue) | — | confirmed | — |  |
| [jamesarslan/ai-memory-system](https://github.com/jamesarslan/ai-memory-system) | — | declared | — |  |
| [jamesarslan/bytewing](https://github.com/jamesarslan/bytewing) | — | declared | — |  |
| [jamesarslan/deskbridge-public](https://github.com/jamesarslan/deskbridge-public) | — | confirmed | — |  |
| [jamesarslan/dialgarden](https://github.com/jamesarslan/dialgarden) | — | confirmed | — |  |
| [jamesarslan/eonwild](https://github.com/jamesarslan/eonwild) | — | declared | — |  |
| [jamesarslan/eva-agent-workspace](https://github.com/jamesarslan/eva-agent-workspace) | — | confirmed | — |  |
| [jamesarslan/gatecraft](https://github.com/jamesarslan/gatecraft) | — | declared | — |  |
| [jamesarslan/jamesarslan](https://github.com/jamesarslan/jamesarslan) | — | confirmed | — |  |
| [jamesarslan/local-agent-workbench](https://github.com/jamesarslan/local-agent-workbench) | — | confirmed | — |  |
| [jamesarslan/local-ai-coding-setup](https://github.com/jamesarslan/local-ai-coding-setup) | — | confirmed | — |  |
| [jamesarslan/photonfall](https://github.com/jamesarslan/photonfall) | — | declared | — |  |
| [jamesarslan/pi20-bench](https://github.com/jamesarslan/pi20-bench) | — | declared | — |  |
| [jamesarslan/plotloom](https://github.com/jamesarslan/plotloom) | — | confirmed | — |  |
| [jamesarslan/rigarcade](https://github.com/jamesarslan/rigarcade) | — | declared | — |  |
| [jamesarslan/roomweave](https://github.com/jamesarslan/roomweave) | — | declared | — |  |
| [jamesarslan/setwise](https://github.com/jamesarslan/setwise) | — | declared | — |  |
| [jamesarslan/shelfshift](https://github.com/jamesarslan/shelfshift) | — | declared | — |  |
| [jamesarslan/stringfield](https://github.com/jamesarslan/stringfield) | — | declared | — |  |
| [jamesarslan/vesperfall](https://github.com/jamesarslan/vesperfall) | — | declared | — |  |
| [jamesarslan/weatherstar-4000-showcase](https://github.com/jamesarslan/weatherstar-4000-showcase) | — | confirmed | — |  |
| [jc-wilson/ValScanner](https://github.com/jc-wilson/ValScanner) | — | confirmed | — |  |
| [jgustave/asic](https://github.com/jgustave/asic) | — | confirmed | — |  |
| [jgustave/bitcoin_miner](https://github.com/jgustave/bitcoin_miner) | — | confirmed | — |  |
| [jgustave/gstack-public](https://github.com/jgustave/gstack-public) | — | confirmed | — |  |
| [jgustave/jtld](https://github.com/jgustave/jtld) | — | confirmed | — |  |
| [jiujiujiur0000/DebPilot](https://github.com/jiujiujiur0000/DebPilot) | — | confirmed | — |  |
| [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) | — | declared | — |  |
| [jLKmDMQk/Rules](https://github.com/jLKmDMQk/Rules) | — | confirmed | — |  |
| [josh-p-dev/Fractalpus](https://github.com/josh-p-dev/Fractalpus) | — | confirmed | — |  |
| [josh-p-dev/jev_logo_finder](https://github.com/josh-p-dev/jev_logo_finder) | — | confirmed | — |  |
| [JunkaiWang-TheoPhy/IntroToQTDA](https://github.com/JunkaiWang-TheoPhy/IntroToQTDA) | — | confirmed | — |  |
| [JunkaiWang-TheoPhy/Tolas-AI4HEP-agent](https://github.com/JunkaiWang-TheoPhy/Tolas-AI4HEP-agent) | — | confirmed | — |  |
| [jush-ai/jush](https://github.com/jush-ai/jush) | — | confirmed | — |  |
| [jwestrob/aksha](https://github.com/jwestrob/aksha) | — | confirmed | — |  |
| [jwestrob/alquemia](https://github.com/jwestrob/alquemia) | — | confirmed | — |  |
| [jwestrob/Bennu](https://github.com/jwestrob/Bennu) | — | confirmed | — |  |
| [jwestrob/planet_gen](https://github.com/jwestrob/planet_gen) | — | confirmed | — |  |
| [jwestrob/Script_Toybox](https://github.com/jwestrob/Script_Toybox) | — | confirmed | — |  |
| [jwestrob/solenoid_finder](https://github.com/jwestrob/solenoid_finder) | — | confirmed | — |  |
| [KaiyuanGONG/177Lu-PSMA-Therapy-Response-Prediction](https://github.com/KaiyuanGONG/177Lu-PSMA-Therapy-Response-Prediction) | — | confirmed | — |  |
| [KaiyuanGONG/formula-to-pixel](https://github.com/KaiyuanGONG/formula-to-pixel) | — | confirmed | — |  |
| [KaiyuanGONG/Gloss](https://github.com/KaiyuanGONG/Gloss) | — | confirmed | — |  |
| [KaiyuanGONG/ML-ReponsePrediction-LuPSMA-RIV2024](https://github.com/KaiyuanGONG/ML-ReponsePrediction-LuPSMA-RIV2024) | — | confirmed | — |  |
| [KaiyuanGONG/OverlayTrans](https://github.com/KaiyuanGONG/OverlayTrans) | — | confirmed | — |  |
| [KaiyuanGONG/PAR-S-Generator](https://github.com/KaiyuanGONG/PAR-S-Generator) | — | confirmed | — |  |
| [KaiyuanGONG/santa-hat-studio](https://github.com/KaiyuanGONG/santa-hat-studio) | — | confirmed | — |  |
| [kherrick/hacker-news](https://github.com/kherrick/hacker-news) | — | declared | — |  |
| [kherrick/news-summary](https://github.com/kherrick/news-summary) | — | declared | — |  |
| [kiroshi-2077/shell-cassandra](https://github.com/kiroshi-2077/shell-cassandra) | — | confirmed | — |  |
| [kkkamur07/active-opd](https://github.com/kkkamur07/active-opd) | — | declared | — |  |
| [kkkamur07/cdtm-community-tool](https://github.com/kkkamur07/cdtm-community-tool) | — | declared | — |  |
| [kkkamur07/eye-window](https://github.com/kkkamur07/eye-window) | — | declared | — |  |
| [kkkamur07/food103seg-calories](https://github.com/kkkamur07/food103seg-calories) | — | confirmed | — |  |
| [kkkamur07/geneformer-distillation](https://github.com/kkkamur07/geneformer-distillation) | — | confirmed | — |  |
| [kkkamur07/indic-modernBERT](https://github.com/kkkamur07/indic-modernBERT) | — | declared | — |  |
| [kkkamur07/nomikos](https://github.com/kkkamur07/nomikos) | — | declared | — |  |
| [kkkamur07/port-sim](https://github.com/kkkamur07/port-sim) | — | confirmed | — |  |
| [kkkamur07/SCA-Paper-Code](https://github.com/kkkamur07/SCA-Paper-Code) | — | declared | — |  |
| [kkkamur07/skima](https://github.com/kkkamur07/skima) | — | confirmed | — |  |
| [kkkamur07/slm](https://github.com/kkkamur07/slm) | — | declared | — |  |
| [kkkamur07/slm-distill](https://github.com/kkkamur07/slm-distill) | — | confirmed | — |  |
| [kkkamur07/TensorTonic-Solutions](https://github.com/kkkamur07/TensorTonic-Solutions) | — | declared | — |  |
| [kkkk2323/droi](https://github.com/kkkk2323/droi) | — | confirmed | — |  |
| [kongtou20070406/BAAA](https://github.com/kongtou20070406/BAAA) | — | confirmed | — |  |
| [kongtou20070406/Beyond-Sequential-Scanning](https://github.com/kongtou20070406/Beyond-Sequential-Scanning) | — | confirmed | — |  |
| [kongtou20070406/FERN-350M-Chat](https://github.com/kongtou20070406/FERN-350M-Chat) | — | confirmed | — |  |
| [kongtou20070406/FERN-Looped-LM](https://github.com/kongtou20070406/FERN-Looped-LM) | — | confirmed | — |  |
| [kongtou20070406/magpie-obelisk-usage](https://github.com/kongtou20070406/magpie-obelisk-usage) | — | confirmed | — |  |
| [kongtou20070406/proofline](https://github.com/kongtou20070406/proofline) | — | confirmed | — |  |
| [kyle0518/ai-course-labs](https://github.com/kyle0518/ai-course-labs) | — | confirmed | — |  |
| [kyle0518/vlsi-course-labs](https://github.com/kyle0518/vlsi-course-labs) | — | confirmed | — |  |
| [lastbattle/MapleLib](https://github.com/lastbattle/MapleLib) | — | confirmed | — |  |
| [lastbattle/WzImg-MCP-Server](https://github.com/lastbattle/WzImg-MCP-Server) | — | confirmed | — |  |
| [ledmaster/AvitoSolution](https://github.com/ledmaster/AvitoSolution) | — | confirmed | — |  |
| [ledmaster/clippy-adagrad](https://github.com/ledmaster/clippy-adagrad) | — | confirmed | — |  |
| [ledmaster/english_tutorials](https://github.com/ledmaster/english_tutorials) | — | confirmed | — |  |
| [ledmaster/gpt-summarizer](https://github.com/ledmaster/gpt-summarizer) | — | confirmed | — |  |
| [ledmaster/learningcandlesticks](https://github.com/ledmaster/learningcandlesticks) | — | confirmed | — |  |
| [ledmaster/machinelearninginadimplencia](https://github.com/ledmaster/machinelearninginadimplencia) | — | confirmed | — |  |
| [ledmaster/meli2020](https://github.com/ledmaster/meli2020) | — | confirmed | — |  |
| [ledmaster/ml-mania-2026](https://github.com/ledmaster/ml-mania-2026) | — | confirmed | — |  |
| [ledmaster/multiple_steps_neural_network](https://github.com/ledmaster/multiple_steps_neural_network) | — | confirmed | — |  |
| [ledmaster/notebooks_tutoriais](https://github.com/ledmaster/notebooks_tutoriais) | — | confirmed | — |  |
| [ledmaster/recomendacaomachinelearning](https://github.com/ledmaster/recomendacaomachinelearning) | — | confirmed | — |  |
| [ledmaster/swing](https://github.com/ledmaster/swing) | — | confirmed | — |  |
| [ledmaster/TimeSeriesForecasting](https://github.com/ledmaster/TimeSeriesForecasting) | — | confirmed | — |  |
| [ledmaster/TutorialEnsemble](https://github.com/ledmaster/TutorialEnsemble) | — | confirmed | — |  |
| [ledmaster/TutorialTitanic](https://github.com/ledmaster/TutorialTitanic) | — | confirmed | — |  |
| [ledmaster/tw-bert](https://github.com/ledmaster/tw-bert) | — | confirmed | — |  |
| [ledmaster/unified-embeddings](https://github.com/ledmaster/unified-embeddings) | — | confirmed | — |  |
| [leeeboo/stryd](https://github.com/leeeboo/stryd) | — | confirmed | — |  |
| [LeoMengTCM/anyrouter-claude-code-proxy](https://github.com/LeoMengTCM/anyrouter-claude-code-proxy) | — | confirmed | — |  |
| [LeoMengTCM/Bibliometric-Data-Consolidation-Tool](https://github.com/LeoMengTCM/Bibliometric-Data-Consolidation-Tool) | — | confirmed | — |  |
| [LeoMengTCM/blunt-review](https://github.com/LeoMengTCM/blunt-review) | — | confirmed | — |  |
| [LeoMengTCM/claude-code-subagent-thinking-fix](https://github.com/LeoMengTCM/claude-code-subagent-thinking-fix) | — | confirmed | — |  |
| [LeoMengTCM/Leo-ROI-Zoom-Tool](https://github.com/LeoMengTCM/Leo-ROI-Zoom-Tool) | — | confirmed | — |  |
| [LeoMengTCM/MockTrade](https://github.com/LeoMengTCM/MockTrade) | — | confirmed | — |  |
| [LeoMengTCM/PERSIST](https://github.com/LeoMengTCM/PERSIST) | — | confirmed | — |  |
| [lichenxicatapple-blip/dev-anywhere](https://github.com/lichenxicatapple-blip/dev-anywhere) | — | confirmed | — |  |
| [ListeningPost/Conjur3Cad](https://github.com/ListeningPost/Conjur3Cad) | — | confirmed | — |  |
| [ListeningPost/conspicuous-compilation](https://github.com/ListeningPost/conspicuous-compilation) | — | confirmed | — |  |
| [ListeningPost/LP-Decision-Audio-12B](https://github.com/ListeningPost/LP-Decision-Audio-12B) | — | confirmed | — |  |
| [ListeningPost/open-firmware-manager](https://github.com/ListeningPost/open-firmware-manager) | — | confirmed | — |  |
| [ListeningPost/steadystate](https://github.com/ListeningPost/steadystate) | — | confirmed | — |  |
| [ListeningPost/vibeline](https://github.com/ListeningPost/vibeline) | — | confirmed | — |  |
| [liuyejinghong/agy-hud](https://github.com/liuyejinghong/agy-hud) | — | confirmed | — |  |
| [liuyejinghong/agy-localpilot](https://github.com/liuyejinghong/agy-localpilot) | — | declared | — |  |
| [liuyejinghong/agy-relay](https://github.com/liuyejinghong/agy-relay) | — | declared | — |  |
| [liuyejinghong/ai-mud](https://github.com/liuyejinghong/ai-mud) | — | confirmed | — |  |
| [liuyejinghong/aiworker-relay](https://github.com/liuyejinghong/aiworker-relay) | — | confirmed | — |  |
| [liuyejinghong/Claude-workflow](https://github.com/liuyejinghong/Claude-workflow) | — | confirmed | — |  |
| [liuyejinghong/field-lab](https://github.com/liuyejinghong/field-lab) | — | confirmed | — |  |
| [liuyejinghong/Kronos](https://github.com/liuyejinghong/Kronos) | — | declared | — |  |
| [liuyejinghong/maintainability-scorecard](https://github.com/liuyejinghong/maintainability-scorecard) | — | declared | — |  |
| [liuyejinghong/Noesis-Agent](https://github.com/liuyejinghong/Noesis-Agent) | — | declared | — |  |
| [liuyejinghong/overfit-guard](https://github.com/liuyejinghong/overfit-guard) | — | declared | — |  |
| [liuyejinghong/quant-field-notes](https://github.com/liuyejinghong/quant-field-notes) | — | confirmed | — |  |
| [liuyejinghong/quant-field-notes-web](https://github.com/liuyejinghong/quant-field-notes-web) | — | confirmed | — |  |
| [liuyejinghong/review-standard](https://github.com/liuyejinghong/review-standard) | — | declared | — |  |
| [liuyejinghong/Tokly](https://github.com/liuyejinghong/Tokly) | — | confirmed | — |  |
| [liuyejinghong/trade-autopsy](https://github.com/liuyejinghong/trade-autopsy) | — | declared | — |  |
| [liuyejinghong/tripwire-bench-site](https://github.com/liuyejinghong/tripwire-bench-site) | — | confirmed | — |  |
| [long2ice/alarmer](https://github.com/long2ice/alarmer) | — | declared | — |  |
| [long2ice/asynch](https://github.com/long2ice/asynch) | — | declared | — |  |
| [long2ice/asyncmy](https://github.com/long2ice/asyncmy) | — | declared | — |  |
| [long2ice/awesome](https://github.com/long2ice/awesome) | — | declared | — |  |
| [long2ice/awesome-web](https://github.com/long2ice/awesome-web) | — | declared | — |  |
| [long2ice/brew](https://github.com/long2ice/brew) | — | declared | — |  |
| [long2ice/chcli](https://github.com/long2ice/chcli) | — | declared | — |  |
| [long2ice/databack](https://github.com/long2ice/databack) | — | declared | — |  |
| [long2ice/devme](https://github.com/long2ice/devme) | — | declared | — |  |
| [long2ice/devme-web](https://github.com/long2ice/devme-web) | — | declared | — |  |
| [long2ice/ergo](https://github.com/long2ice/ergo) | — | declared | — |  |
| [long2ice/fastapi-cache](https://github.com/long2ice/fastapi-cache) | — | confirmed | — |  |
| [long2ice/fastapi-limiter](https://github.com/long2ice/fastapi-limiter) | — | declared | — |  |
| [long2ice/fastapi-monitor](https://github.com/long2ice/fastapi-monitor) | — | declared | — |  |
| [long2ice/fastapi-rest](https://github.com/long2ice/fastapi-rest) | — | declared | — |  |
| [long2ice/fettler](https://github.com/long2ice/fettler) | — | declared | — |  |
| [long2ice/fibers](https://github.com/long2ice/fibers) | — | confirmed | — |  |
| [long2ice/gema](https://github.com/long2ice/gema) | — | declared | — |  |
| [long2ice/gema-web](https://github.com/long2ice/gema-web) | — | declared | — |  |
| [long2ice/homepage](https://github.com/long2ice/homepage) | — | declared | — |  |
| [long2ice/kanp](https://github.com/long2ice/kanp) | — | declared | — |  |
| [long2ice/longurl](https://github.com/long2ice/longurl) | — | declared | — |  |
| [long2ice/meilisync](https://github.com/long2ice/meilisync) | — | confirmed | — |  |
| [long2ice/mysql](https://github.com/long2ice/mysql) | — | declared | — |  |
| [long2ice/rearq](https://github.com/long2ice/rearq) | — | declared | — |  |
| [long2ice/s3web](https://github.com/long2ice/s3web) | — | declared | — |  |
| [long2ice/swagin](https://github.com/long2ice/swagin) | — | declared | — |  |
| [long2ice/synch](https://github.com/long2ice/synch) | — | declared | — |  |
| [long2ice/trader](https://github.com/long2ice/trader) | — | declared | — |  |
| [long2ice/xiaoai](https://github.com/long2ice/xiaoai) | — | declared | — |  |
| [lotar/dunno-engine](https://github.com/lotar/dunno-engine) | — | confirmed | — |  |
| [lpjiang97/dynamic-predictive-coding](https://github.com/lpjiang97/dynamic-predictive-coding) | — | confirmed | — |  |
| [lpjiang97/Neural-Style-Transfer](https://github.com/lpjiang97/Neural-Style-Transfer) | — | confirmed | — |  |
| [lpjiang97/SimpleDB](https://github.com/lpjiang97/SimpleDB) | — | confirmed | — |  |
| [lpjiang97/slingsync](https://github.com/lpjiang97/slingsync) | — | confirmed | — |  |
| [lpjiang97/sparse-coding](https://github.com/lpjiang97/sparse-coding) | — | confirmed | — |  |
| [Lucas-promax/PrivacyGate](https://github.com/Lucas-promax/PrivacyGate) | — | confirmed | — |  |
| [luojiaping/Operit-wiki](https://github.com/luojiaping/Operit-wiki) | — | confirmed | — |  |
| [M2artiD/flowith-mcp](https://github.com/M2artiD/flowith-mcp) | — | confirmed | — |  |
| [M2artiD/flowith-terminal-agent](https://github.com/M2artiD/flowith-terminal-agent) | — | confirmed | — |  |
| [M2artiD/M2artiD.github.io](https://github.com/M2artiD/M2artiD.github.io) | — | confirmed | — |  |
| [M2artiD/pis](https://github.com/M2artiD/pis) | — | confirmed | — |  |
| [M2artiD/pis-harness](https://github.com/M2artiD/pis-harness) | — | confirmed | — |  |
| [MaggotHATE/Llama_chat](https://github.com/MaggotHATE/Llama_chat) | — | confirmed | — |  |
| [mahmoudimus/feed](https://github.com/mahmoudimus/feed) | — | declared | — |  |
| [Makk9609/dsh-find-viewer](https://github.com/Makk9609/dsh-find-viewer) | — | confirmed | — |  |
| [Makk9609/dsh-send-lock](https://github.com/Makk9609/dsh-send-lock) | — | confirmed | — |  |
| [Makk9609/dsh-session-mark](https://github.com/Makk9609/dsh-session-mark) | — | confirmed | — |  |
| [Makk9609/Stellaris-Proper-Names-Back-to-English](https://github.com/Makk9609/Stellaris-Proper-Names-Back-to-English) | — | confirmed | — |  |
| [mark9804/computer-history-mcp](https://github.com/mark9804/computer-history-mcp) | — | confirmed | — |  |
| [michaeldeblok/CIS-controls-checker](https://github.com/michaeldeblok/CIS-controls-checker) | — | confirmed | — |  |
| [michaeldeblok/PowerShell_Scripts](https://github.com/michaeldeblok/PowerShell_Scripts) | — | confirmed | — |  |
| [michaellee8/ifdariowin](https://github.com/michaellee8/ifdariowin) | — | confirmed | — |  |
| [minglu6/botbus](https://github.com/minglu6/botbus) | — | confirmed | — |  |
| [minglu6/dsh-android](https://github.com/minglu6/dsh-android) | — | confirmed | — |  |
| [minglu6/dsh-provider-qoder](https://github.com/minglu6/dsh-provider-qoder) | — | confirmed | — |  |
| [minglu6/pi-android](https://github.com/minglu6/pi-android) | — | confirmed | — |  |
| [mmorri/archmuse](https://github.com/mmorri/archmuse) | — | confirmed | — |  |
| [mmorri/cuda-demux](https://github.com/mmorri/cuda-demux) | — | confirmed | — |  |
| [mmorri/gun_haskell](https://github.com/mmorri/gun_haskell) | — | confirmed | — |  |
| [mmorri/mauriziomorri.github.io](https://github.com/mmorri/mauriziomorri.github.io) | — | confirmed | — |  |
| [mmorri/mental-health-assistant](https://github.com/mmorri/mental-health-assistant) | — | confirmed | — |  |
| [mmorri/monti](https://github.com/mmorri/monti) | — | confirmed | — |  |
| [mmorri/multigh](https://github.com/mmorri/multigh) | — | confirmed | — |  |
| [mmorri/opsi](https://github.com/mmorri/opsi) | — | confirmed | — |  |
| [mmorri/phdata_challange](https://github.com/mmorri/phdata_challange) | — | confirmed | — |  |
| [mmorri/pimpmydrone](https://github.com/mmorri/pimpmydrone) | — | confirmed | — |  |
| [mmorri/portfolio](https://github.com/mmorri/portfolio) | — | confirmed | — |  |
| [mmorri/samsung-galaxybook-5g](https://github.com/mmorri/samsung-galaxybook-5g) | — | confirmed | — |  |
| [mmorri/samsung-galaxybook-audio](https://github.com/mmorri/samsung-galaxybook-audio) | — | confirmed | — |  |
| [mmorri/stupdf](https://github.com/mmorri/stupdf) | — | confirmed | — |  |
| [mmorri/thoughtful-ai-agent](https://github.com/mmorri/thoughtful-ai-agent) | — | confirmed | — |  |
| [mmorri/wmaps](https://github.com/mmorri/wmaps) | — | confirmed | — |  |
| [moruku36/tech-research-notes](https://github.com/moruku36/tech-research-notes) | — | declared | — |  |
| [muhammadyusuf-kurbonov/aabdumavlon-bot-splitter](https://github.com/muhammadyusuf-kurbonov/aabdumavlon-bot-splitter) | — | confirmed | — |  |
| [muhammadyusuf-kurbonov/anti-delay](https://github.com/muhammadyusuf-kurbonov/anti-delay) | — | confirmed | — |  |
| [muhammadyusuf-kurbonov/cash-debt-and-loans](https://github.com/muhammadyusuf-kurbonov/cash-debt-and-loans) | — | confirmed | — |  |
| [muhammadyusuf-kurbonov/claude-dcp](https://github.com/muhammadyusuf-kurbonov/claude-dcp) | — | confirmed | — |  |
| [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) | — | declared | — |  |
| [ncclab-sustech/BrainFLORA](https://github.com/ncclab-sustech/BrainFLORA) | — | confirmed | — |  |
| [ncclab-sustech/MindPilot](https://github.com/ncclab-sustech/MindPilot) | — | confirmed | — |  |
| [Nedian0Brien/ARES](https://github.com/Nedian0Brien/ARES) | — | confirmed | — |  |
| [Nedian0Brien/ARIS](https://github.com/Nedian0Brien/ARIS) | — | declared | — |  |
| [Nedian0Brien/hwpx-genai-template-agent](https://github.com/Nedian0Brien/hwpx-genai-template-agent) | — | declared | — |  |
| [Nedian0Brien/korean-law-data-tools](https://github.com/Nedian0Brien/korean-law-data-tools) | — | declared | — |  |
| [Nedian0Brien/korean-legal-document-parser](https://github.com/Nedian0Brien/korean-legal-document-parser) | — | confirmed | — |  |
| [Nedian0Brien/LegalAmendmentSummarizationModel](https://github.com/Nedian0Brien/LegalAmendmentSummarizationModel) | — | confirmed | — |  |
| [Nedian0Brien/obsidian-graph-sync](https://github.com/Nedian0Brien/obsidian-graph-sync) | — | declared | — |  |
| [Nedian0Brien/PaperCanvas](https://github.com/Nedian0Brien/PaperCanvas) | — | declared | — |  |
| [Nedian0Brien/PrismLog](https://github.com/Nedian0Brien/PrismLog) | — | confirmed | — |  |
| [Nedian0Brien/research_dashboard](https://github.com/Nedian0Brien/research_dashboard) | — | confirmed | — |  |
| [Nedian0Brien/small-to-big-rag-chunker](https://github.com/Nedian0Brien/small-to-big-rag-chunker) | — | confirmed | — |  |
| [Nedian0Brien/VocaLoop](https://github.com/Nedian0Brien/VocaLoop) | — | confirmed | — |  |
| [negativegluon/COM](https://github.com/negativegluon/COM) | — | confirmed | — |  |
| [negativegluon/dsh-cordis-panel-tools](https://github.com/negativegluon/dsh-cordis-panel-tools) | — | confirmed | — |  |
| [negativegluon/dsh-cxsm](https://github.com/negativegluon/dsh-cxsm) | — | confirmed | — |  |
| [negativegluon/genai2agent-relay](https://github.com/negativegluon/genai2agent-relay) | — | confirmed | — |  |
| [negativegluon/Model-training-noticer](https://github.com/negativegluon/Model-training-noticer) | — | confirmed | — |  |
| [negativegluon/qq_legendary_bot](https://github.com/negativegluon/qq_legendary_bot) | — | confirmed | — |  |
| [Neko-Yukari/aria2-mcp](https://github.com/Neko-Yukari/aria2-mcp) | — | confirmed | — |  |
| [Neko-Yukari/docx-design-skill](https://github.com/Neko-Yukari/docx-design-skill) | — | confirmed | — |  |
| [Neko-Yukari/loadmoreonce](https://github.com/Neko-Yukari/loadmoreonce) | — | confirmed | — |  |
| [Neko-Yukari/marlproject](https://github.com/Neko-Yukari/marlproject) | — | confirmed | — |  |
| [Neko-Yukari/RimLumen](https://github.com/Neko-Yukari/RimLumen) | — | declared | — |  |
| [Neko-Yukari/tripo-studio-mcp](https://github.com/Neko-Yukari/tripo-studio-mcp) | — | confirmed | — |  |
| [neon9809/fnos-dashboard](https://github.com/neon9809/fnos-dashboard) | — | confirmed | — |  |
| [NeonStarrySky/NeonEngine](https://github.com/NeonStarrySky/NeonEngine) | — | confirmed | — |  |
| [newjordan/AI_Exterior_Visualizer](https://github.com/newjordan/AI_Exterior_Visualizer) | — | declared | — |  |
| [newjordan/angelX](https://github.com/newjordan/angelX) | — | declared | — |  |
| [newjordan/BlockN](https://github.com/newjordan/BlockN) | — | declared | — |  |
| [newjordan/buglab_cerebras](https://github.com/newjordan/buglab_cerebras) | — | declared | — |  |
| [newjordan/cellwaveGPU](https://github.com/newjordan/cellwaveGPU) | — | declared | — |  |
| [newjordan/Cellwaves](https://github.com/newjordan/Cellwaves) | — | declared | — |  |
| [newjordan/claudes-little-naughtyboy](https://github.com/newjordan/claudes-little-naughtyboy) | — | declared | — |  |
| [newjordan/crabmusic](https://github.com/newjordan/crabmusic) | — | declared | — |  |
| [newjordan/Cuda_Chess_Combat](https://github.com/newjordan/Cuda_Chess_Combat) | — | declared | — |  |
| [newjordan/dotmax](https://github.com/newjordan/dotmax) | — | declared | — |  |
| [newjordan/fireturd-lite](https://github.com/newjordan/fireturd-lite) | — | declared | — |  |
| [newjordan/gamestudio-tools](https://github.com/newjordan/gamestudio-tools) | — | declared | — |  |
| [newjordan/glass](https://github.com/newjordan/glass) | — | confirmed | — |  |
| [newjordan/h3_band_TFCV](https://github.com/newjordan/h3_band_TFCV) | — | declared | — |  |
| [newjordan/hal-module-builder](https://github.com/newjordan/hal-module-builder) | — | declared | — |  |
| [newjordan/hands-research-oss](https://github.com/newjordan/hands-research-oss) | — | declared | — |  |
| [newjordan/hermes-nemotron-embed](https://github.com/newjordan/hermes-nemotron-embed) | — | declared | — |  |
| [newjordan/lagunaB70](https://github.com/newjordan/lagunaB70) | — | declared | — |  |
| [newjordan/mainline](https://github.com/newjordan/mainline) | — | declared | — |  |
| [newjordan/memory-sovereignty-hackathon](https://github.com/newjordan/memory-sovereignty-hackathon) | — | confirmed | — |  |
| [newjordan/myradio](https://github.com/newjordan/myradio) | — | declared | — |  |
| [newjordan/NexN2-B70-Turbo](https://github.com/newjordan/NexN2-B70-Turbo) | — | confirmed | — |  |
| [newjordan/omaradio](https://github.com/newjordan/omaradio) | — | declared | — |  |
| [newjordan/omarchy-myradio](https://github.com/newjordan/omarchy-myradio) | — | declared | — |  |
| [newjordan/Ornith-1.0-35B-B70-Turbo](https://github.com/newjordan/Ornith-1.0-35B-B70-Turbo) | — | confirmed | — |  |
| [newjordan/overwatch](https://github.com/newjordan/overwatch) | — | declared | — |  |
| [newjordan/PDF-Chapter-Chunker](https://github.com/newjordan/PDF-Chapter-Chunker) | — | declared | — |  |
| [newjordan/quest-turbo](https://github.com/newjordan/quest-turbo) | — | declared | — |  |
| [newjordan/research-collator-public-prep](https://github.com/newjordan/research-collator-public-prep) | — | declared | — |  |
| [newjordan/Sacred-grid.art](https://github.com/newjordan/Sacred-grid.art) | — | declared | — |  |
| [newjordan/shape-forge-css](https://github.com/newjordan/shape-forge-css) | — | confirmed | — |  |
| [newjordan/slipgram](https://github.com/newjordan/slipgram) | — | declared | — |  |
| [newjordan/soul-forge-rc](https://github.com/newjordan/soul-forge-rc) | — | confirmed | — |  |
| [newjordan/uvmagic](https://github.com/newjordan/uvmagic) | — | declared | — |  |
| [newjordan/YUE2_chantless_1.3B](https://github.com/newjordan/YUE2_chantless_1.3B) | — | confirmed | — |  |
| [NikolaFC/agent-mesh](https://github.com/NikolaFC/agent-mesh) | — | confirmed | — |  |
| [NikolaFC/memory-pyramid-architecture](https://github.com/NikolaFC/memory-pyramid-architecture) | — | confirmed | — |  |
| [nnnmouse/steamcleaner](https://github.com/nnnmouse/steamcleaner) | — | confirmed | — |  |
| [nodecook/agent](https://github.com/nodecook/agent) | — | declared | — |  |
| [nxame/awesome](https://github.com/nxame/awesome) | — | declared | — |  |
| [OrzMiku/dotfiles](https://github.com/OrzMiku/dotfiles) | — | confirmed | — |  |
| [philogicae/telegram-agent-mcp-client](https://github.com/philogicae/telegram-agent-mcp-client) | — | confirmed | — |  |
| [phinehas2020/printer_app_refactor](https://github.com/phinehas2020/printer_app_refactor) | — | confirmed | — |  |
| [phinehas2020/shopify-odoo-restock](https://github.com/phinehas2020/shopify-odoo-restock) | — | confirmed | — |  |
| [pionier2026/anti-anthropic-concept](https://github.com/pionier2026/anti-anthropic-concept) | — | confirmed | — |  |
| [pionier2026/C-code](https://github.com/pionier2026/C-code) | — | confirmed | — |  |
| [pionier2026/learning-project](https://github.com/pionier2026/learning-project) | — | confirmed | — |  |
| [prakhar28/daily-ai-digest](https://github.com/prakhar28/daily-ai-digest) | — | declared | — |  |
| [prakhar28/prakhar28](https://github.com/prakhar28/prakhar28) | — | declared | — |  |
| [project-tharsis/.github](https://github.com/project-tharsis/.github) | — | confirmed | — |  |
| [project-tharsis/claude-code-telegram-kit](https://github.com/project-tharsis/claude-code-telegram-kit) | — | confirmed | — |  |
| [PurinNyova/airforce-image-mcp](https://github.com/PurinNyova/airforce-image-mcp) | — | confirmed | — |  |
| [PurinNyova/ComfyUI-OpenAI-API-Adapter](https://github.com/PurinNyova/ComfyUI-OpenAI-API-Adapter) | — | confirmed | — |  |
| [PurinNyova/Image-Humanizer](https://github.com/PurinNyova/Image-Humanizer) | — | confirmed | — |  |
| [PurinNyova/NyovaRemote](https://github.com/PurinNyova/NyovaRemote) | — | confirmed | — |  |
| [PurinNyova/YT-DLP](https://github.com/PurinNyova/YT-DLP) | — | confirmed | — |  |
| [qist/iptv-static-scan](https://github.com/qist/iptv-static-scan) | — | confirmed | — |  |
| [qist/livetv](https://github.com/qist/livetv) | — | confirmed | — |  |
| [qist/relaycheck](https://github.com/qist/relaycheck) | — | confirmed | — |  |
| [qist/speedcheck](https://github.com/qist/speedcheck) | — | confirmed | — |  |
| [qist/tvgate](https://github.com/qist/tvgate) | — | confirmed | — |  |
| [rayhanadev/air75-meter](https://github.com/rayhanadev/air75-meter) | — | confirmed | — |  |
| [rayhanadev/ally](https://github.com/rayhanadev/ally) | — | declared | — |  |
| [rayhanadev/Amazon-CLI](https://github.com/rayhanadev/Amazon-CLI) | — | confirmed | — |  |
| [rayhanadev/bitcrush](https://github.com/rayhanadev/bitcrush) | — | confirmed | — |  |
| [rayhanadev/blue](https://github.com/rayhanadev/blue) | — | confirmed | — |  |
| [rayhanadev/claude-petpet](https://github.com/rayhanadev/claude-petpet) | — | confirmed | — |  |
| [rayhanadev/cnit155](https://github.com/rayhanadev/cnit155) | — | confirmed | — |  |
| [rayhanadev/crosis4furrets](https://github.com/rayhanadev/crosis4furrets) | — | confirmed | — |  |
| [rayhanadev/dataannotation-take-home](https://github.com/rayhanadev/dataannotation-take-home) | — | declared | — |  |
| [rayhanadev/edge](https://github.com/rayhanadev/edge) | — | declared | — |  |
| [rayhanadev/effect-env](https://github.com/rayhanadev/effect-env) | — | confirmed | — |  |
| [rayhanadev/evergreen-rag](https://github.com/rayhanadev/evergreen-rag) | — | declared | — |  |
| [rayhanadev/Ext4Kit](https://github.com/rayhanadev/Ext4Kit) | — | confirmed | — |  |
| [rayhanadev/find-me](https://github.com/rayhanadev/find-me) | — | confirmed | — |  |
| [rayhanadev/find-my-api](https://github.com/rayhanadev/find-my-api) | — | declared | — |  |
| [rayhanadev/folio](https://github.com/rayhanadev/folio) | — | confirmed | — |  |
| [rayhanadev/furretcss](https://github.com/rayhanadev/furretcss) | — | confirmed | — |  |
| [rayhanadev/git-esque](https://github.com/rayhanadev/git-esque) | — | confirmed | — |  |
| [rayhanadev/gql-query-creator](https://github.com/rayhanadev/gql-query-creator) | — | confirmed | — |  |
| [rayhanadev/iroh-ts](https://github.com/rayhanadev/iroh-ts) | — | confirmed | — |  |
| [rayhanadev/janus](https://github.com/rayhanadev/janus) | — | confirmed | — |  |
| [rayhanadev/katto](https://github.com/rayhanadev/katto) | — | declared | — |  |
| [rayhanadev/leetcode-daily-agent](https://github.com/rayhanadev/leetcode-daily-agent) | — | declared | — |  |
| [rayhanadev/lightfetch](https://github.com/rayhanadev/lightfetch) | — | confirmed | — |  |
| [rayhanadev/memoria-app](https://github.com/rayhanadev/memoria-app) | — | confirmed | — |  |
| [rayhanadev/minecraft-brainrot-generator](https://github.com/rayhanadev/minecraft-brainrot-generator) | — | declared | — |  |
| [rayhanadev/miolab-clickfix-analysis](https://github.com/rayhanadev/miolab-clickfix-analysis) | — | confirmed | — |  |
| [rayhanadev/myviewcounts](https://github.com/rayhanadev/myviewcounts) | — | confirmed | — |  |
| [rayhanadev/normical](https://github.com/rayhanadev/normical) | — | confirmed | — |  |
| [rayhanadev/notion-fs](https://github.com/rayhanadev/notion-fs) | — | confirmed | — |  |
| [rayhanadev/oura](https://github.com/rayhanadev/oura) | — | confirmed | — |  |
| [rayhanadev/oxclippy](https://github.com/rayhanadev/oxclippy) | — | declared | — |  |
| [rayhanadev/oxray](https://github.com/rayhanadev/oxray) | — | declared | — |  |
| [rayhanadev/paint-the-street](https://github.com/rayhanadev/paint-the-street) | — | declared | — |  |
| [rayhanadev/pdc-add-additionals](https://github.com/rayhanadev/pdc-add-additionals) | — | declared | — |  |
| [rayhanadev/personal-website-v1](https://github.com/rayhanadev/personal-website-v1) | — | confirmed | — |  |
| [rayhanadev/personal-website-v5](https://github.com/rayhanadev/personal-website-v5) | — | confirmed | — |  |
| [rayhanadev/prizm](https://github.com/rayhanadev/prizm) | — | confirmed | — |  |
| [rayhanadev/purdue-menu-tui](https://github.com/rayhanadev/purdue-menu-tui) | — | declared | — |  |
| [rayhanadev/Python-Interpreter](https://github.com/rayhanadev/Python-Interpreter) | — | confirmed | — |  |
| [rayhanadev/rayhanadev](https://github.com/rayhanadev/rayhanadev) | — | declared | — |  |
| [rayhanadev/red](https://github.com/rayhanadev/red) | — | confirmed | — |  |
| [rayhanadev/ReplAuth-React-Component](https://github.com/rayhanadev/ReplAuth-React-Component) | — | confirmed | — |  |
| [rayhanadev/Replit-Protocol-Conman](https://github.com/rayhanadev/Replit-Protocol-Conman) | — | confirmed | — |  |
| [rayhanadev/replit-token-dump](https://github.com/rayhanadev/replit-token-dump) | — | confirmed | — |  |
| [rayhanadev/rexmote](https://github.com/rayhanadev/rexmote) | — | confirmed | — |  |
| [rayhanadev/screens](https://github.com/rayhanadev/screens) | — | declared | — |  |
| [rayhanadev/self-augmenting-agentic-loop](https://github.com/rayhanadev/self-augmenting-agentic-loop) | — | declared | — |  |
| [rayhanadev/sharex-cloudflare-workers](https://github.com/rayhanadev/sharex-cloudflare-workers) | — | confirmed | — |  |
| [rayhanadev/sing](https://github.com/rayhanadev/sing) | — | confirmed | — |  |
| [rayhanadev/smart-sleep](https://github.com/rayhanadev/smart-sleep) | — | confirmed | — |  |
| [rayhanadev/spirio-hackathon](https://github.com/rayhanadev/spirio-hackathon) | — | confirmed | — |  |
| [rayhanadev/tech120-pwmanager](https://github.com/rayhanadev/tech120-pwmanager) | — | declared | — |  |
| [rayhanadev/termpura](https://github.com/rayhanadev/termpura) | — | confirmed | — |  |
| [rayhanadev/truffler](https://github.com/rayhanadev/truffler) | — | declared | — |  |
| [rayhanadev/unwdk](https://github.com/rayhanadev/unwdk) | — | declared | — |  |
| [rayhanadev/v0-pixel-campfire-animation](https://github.com/rayhanadev/v0-pixel-campfire-animation) | — | confirmed | — |  |
| [rayhanadev/verdex](https://github.com/rayhanadev/verdex) | — | declared | — |  |
| [rayhanadev/zipf-law](https://github.com/rayhanadev/zipf-law) | — | declared | — |  |
| [RaymondVoldemortFu/Char_Recognizer_FDU](https://github.com/RaymondVoldemortFu/Char_Recognizer_FDU) | — | confirmed | — |  |
| [RaymondVoldemortFu/cuda_agent](https://github.com/RaymondVoldemortFu/cuda_agent) | — | confirmed | — |  |
| [RaymondVoldemortFu/Math-Solver-FDU-AI](https://github.com/RaymondVoldemortFu/Math-Solver-FDU-AI) | — | confirmed | — |  |
| [RaymondVoldemortFu/MidAgeGame](https://github.com/RaymondVoldemortFu/MidAgeGame) | — | confirmed | — |  |
| [RaymondVoldemortFu/vehicle-repair-management](https://github.com/RaymondVoldemortFu/vehicle-repair-management) | — | confirmed | — |  |
| [reitowo/BilibiliUp](https://github.com/reitowo/BilibiliUp) | — | confirmed | — |  |
| [reitowo/blivechat-reito](https://github.com/reitowo/blivechat-reito) | — | confirmed | — |  |
| [reitowo/js-debug-issue-1](https://github.com/reitowo/js-debug-issue-1) | — | confirmed | — |  |
| [reitowo/k1ee](https://github.com/reitowo/k1ee) | — | confirmed | — |  |
| [reitowo/LivestreamExtract](https://github.com/reitowo/LivestreamExtract) | — | confirmed | — |  |
| [rmb707/Duos-Public](https://github.com/rmb707/Duos-Public) | — | confirmed | — |  |
| [rmb707/Go2FSR4](https://github.com/rmb707/Go2FSR4) | — | confirmed | — |  |
| [rmb707/RhymeLM](https://github.com/rmb707/RhymeLM) | — | confirmed | — |  |
| [Roland4396/gemini-openai-proxy](https://github.com/Roland4396/gemini-openai-proxy) | — | confirmed | — |  |
| [Rycen7822/Kvasir-agent](https://github.com/Rycen7822/Kvasir-agent) | — | confirmed | — |  |
| [seoeaa/li_auto_monitor](https://github.com/seoeaa/li_auto_monitor) | — | confirmed | — |  |
| [seoeaa/perfume_control_flutter](https://github.com/seoeaa/perfume_control_flutter) | — | confirmed | — |  |
| [seoeaa/slim_translate](https://github.com/seoeaa/slim_translate) | — | confirmed | — |  |
| [seoeaa/slim_tts](https://github.com/seoeaa/slim_tts) | — | confirmed | — |  |
| [seoeaa/yandex-direct-mcp](https://github.com/seoeaa/yandex-direct-mcp) | — | confirmed | — |  |
| [sergiotapia/chroma](https://github.com/sergiotapia/chroma) | — | confirmed | — |  |
| [sergiotapia/filesize](https://github.com/sergiotapia/filesize) | — | confirmed | — |  |
| [sergiotapia/joyscroller](https://github.com/sergiotapia/joyscroller) | — | confirmed | — |  |
| [sergiotapia/nimlings](https://github.com/sergiotapia/nimlings) | — | confirmed | — |  |
| [sergiotapia/torrentinim](https://github.com/sergiotapia/torrentinim) | — | confirmed | — |  |
| [serviroo/RooSync](https://github.com/serviroo/RooSync) | — | confirmed | — |  |
| [shanedertrain/inkling-cmp-engine](https://github.com/shanedertrain/inkling-cmp-engine) | — | confirmed | — |  |
| [shanedertrain/jlink-loader](https://github.com/shanedertrain/jlink-loader) | — | confirmed | — |  |
| [shanedertrain/logseq_calendar_posting](https://github.com/shanedertrain/logseq_calendar_posting) | — | confirmed | — |  |
| [shaoyanji/cmdstack](https://github.com/shaoyanji/cmdstack) | — | confirmed | — |  |
| [shaoyanji/haochi](https://github.com/shaoyanji/haochi) | — | confirmed | — |  |
| [shaoyanji/nixconfig](https://github.com/shaoyanji/nixconfig) | — | confirmed | — |  |
| [shaoyanji/pythonanywhere](https://github.com/shaoyanji/pythonanywhere) | — | confirmed | — |  |
| [shaoyanji/react-finance-app](https://github.com/shaoyanji/react-finance-app) | — | confirmed | — |  |
| [sib-jhpark/threeFinger](https://github.com/sib-jhpark/threeFinger) | — | confirmed | — |  |
| [solo-race/global-skill-router](https://github.com/solo-race/global-skill-router) | — | confirmed | — |  |
| [solo-race/SVG-yueyue-drawing-code](https://github.com/solo-race/SVG-yueyue-drawing-code) | — | confirmed | — |  |
| [solo-race/yuri-writing-skill-public](https://github.com/solo-race/yuri-writing-skill-public) | — | confirmed | — |  |
| [SolverNotConverging/FDFD](https://github.com/SolverNotConverging/FDFD) | — | confirmed | — |  |
| [SolverNotConverging/FDTD](https://github.com/SolverNotConverging/FDTD) | — | confirmed | — |  |
| [SolverNotConverging/FEM](https://github.com/SolverNotConverging/FEM) | — | confirmed | — |  |
| [SolverNotConverging/RayTracing](https://github.com/SolverNotConverging/RayTracing) | — | confirmed | — |  |
| [sora32127/healthy-person-emulator-dotorg](https://github.com/sora32127/healthy-person-emulator-dotorg) | — | confirmed | — |  |
| [srose69/optiq](https://github.com/srose69/optiq) | — | confirmed | — |  |
| [SteveShi/inkies](https://github.com/SteveShi/inkies) | — | confirmed | — |  |
| [SteveShi/MacSSH](https://github.com/SteveShi/MacSSH) | — | confirmed | — |  |
| [SteveShi/MactermKit](https://github.com/SteveShi/MactermKit) | — | confirmed | — |  |
| [SteveShi/Maltex](https://github.com/SteveShi/Maltex) | — | confirmed | — |  |
| [Suzanneisgenius/sqldata](https://github.com/Suzanneisgenius/sqldata) | — | declared | — |  |
| [szarkans/ai-wrapped](https://github.com/szarkans/ai-wrapped) | — | confirmed | — |  |
| [szarkans/catovasy](https://github.com/szarkans/catovasy) | — | confirmed | — |  |
| [szarkans/dailyfeels](https://github.com/szarkans/dailyfeels) | — | confirmed | — |  |
| [szarkans/dont-forget](https://github.com/szarkans/dont-forget) | — | confirmed | — |  |
| [szarkans/everest-3d](https://github.com/szarkans/everest-3d) | — | confirmed | — |  |
| [szarkans/four-series-time-chart](https://github.com/szarkans/four-series-time-chart) | — | confirmed | — |  |
| [szarkans/gamble-with-claude-code](https://github.com/szarkans/gamble-with-claude-code) | — | confirmed | — |  |
| [szarkans/gamble-your-tokens](https://github.com/szarkans/gamble-your-tokens) | — | confirmed | — |  |
| [szarkans/lolcat_rus](https://github.com/szarkans/lolcat_rus) | — | confirmed | — |  |
| [szarkans/multi](https://github.com/szarkans/multi) | — | confirmed | — |  |
| [szarkans/stellarity_lite](https://github.com/szarkans/stellarity_lite) | — | confirmed | — |  |
| [szarkans/ultimate-fat-loss-guide](https://github.com/szarkans/ultimate-fat-loss-guide) | — | confirmed | — |  |
| [tahirkodx/tahirkodx](https://github.com/tahirkodx/tahirkodx) | — | declared | — |  |
| [tcoatswo/agentshield](https://github.com/tcoatswo/agentshield) | — | confirmed | — |  |
| [tcoatswo/beacon-to-blue](https://github.com/tcoatswo/beacon-to-blue) | — | confirmed | — |  |
| [tcoatswo/crystal-beacon-lab](https://github.com/tcoatswo/crystal-beacon-lab) | — | confirmed | — |  |
| [tcoatswo/cve-watch](https://github.com/tcoatswo/cve-watch) | — | confirmed | — |  |
| [tcoatswo/greedbot-python-sdk](https://github.com/tcoatswo/greedbot-python-sdk) | — | confirmed | — |  |
| [Team-Quaver/liino](https://github.com/Team-Quaver/liino) | — | confirmed | — |  |
| [tear-labs/nakedvn-experiments](https://github.com/tear-labs/nakedvn-experiments) | — | confirmed | — |  |
| [the-shop/ts-skills](https://github.com/the-shop/ts-skills) | — | confirmed | — |  |
| [the-shop/weightscan](https://github.com/the-shop/weightscan) | — | confirmed | — |  |
| [TheBigEye/monarch-os](https://github.com/TheBigEye/monarch-os) | — | confirmed | — |  |
| [theesfeld/buffer-background](https://github.com/theesfeld/buffer-background) | — | confirmed | — |  |
| [theesfeld/nm](https://github.com/theesfeld/nm) | — | confirmed | — |  |
| [theesfeld/presswork](https://github.com/theesfeld/presswork) | — | confirmed | — |  |
| [theesfeld/scalk-ios](https://github.com/theesfeld/scalk-ios) | — | confirmed | — |  |
| [theesfeld/scratchbuf-ios](https://github.com/theesfeld/scratchbuf-ios) | — | confirmed | — |  |
| [theesfeld/theesfeld.github.io](https://github.com/theesfeld/theesfeld.github.io) | — | confirmed | — |  |
| [tkuipers/balto](https://github.com/tkuipers/balto) | — | confirmed | — |  |
| [TKY-27/flow-pk](https://github.com/TKY-27/flow-pk) | — | confirmed | — |  |
| [trail-b1az3r/HyperNix-pip](https://github.com/trail-b1az3r/HyperNix-pip) | — | confirmed | — |  |
| [trail-b1az3r/spire-shell](https://github.com/trail-b1az3r/spire-shell) | — | confirmed | — |  |
| [trail-b1az3r/vivify-quest](https://github.com/trail-b1az3r/vivify-quest) | — | confirmed | — |  |
| [TriDefender/Android.cpp](https://github.com/TriDefender/Android.cpp) | — | confirmed | — |  |
| [TriDefender/jina-embedding-server](https://github.com/TriDefender/jina-embedding-server) | — | confirmed | — |  |
| [TriDefender/OpenCorde](https://github.com/TriDefender/OpenCorde) | — | confirmed | — |  |
| [txchen/git-remote-cloak](https://github.com/txchen/git-remote-cloak) | — | confirmed | — |  |
| [txchen/govault](https://github.com/txchen/govault) | — | confirmed | — |  |
| [udayalawa/input-specific-masking](https://github.com/udayalawa/input-specific-masking) | — | confirmed | — |  |
| [uncat2310/catbox-imagehost](https://github.com/uncat2310/catbox-imagehost) | — | confirmed | — |  |
| [uncat2310/CatViewer](https://github.com/uncat2310/CatViewer) | — | confirmed | — |  |
| [unknowbug/CoreSwap](https://github.com/unknowbug/CoreSwap) | — | confirmed | — |  |
| [unknowbug/qlens](https://github.com/unknowbug/qlens) | — | confirmed | — |  |
| [UnnamedOrange/Anki-Cards](https://github.com/UnnamedOrange/Anki-Cards) | — | confirmed | — |  |
| [UnnamedOrange/HFP](https://github.com/UnnamedOrange/HFP) | — | confirmed | — |  |
| [UnnamedOrange/Hook-DirectInput](https://github.com/UnnamedOrange/Hook-DirectInput) | — | confirmed | — |  |
| [UnnamedOrange/loguruin](https://github.com/UnnamedOrange/loguruin) | — | confirmed | — |  |
| [UnnamedOrange/marktex](https://github.com/UnnamedOrange/marktex) | — | confirmed | — |  |
| [UnnamedOrange/memory-reader](https://github.com/UnnamedOrange/memory-reader) | — | confirmed | — |  |
| [UnnamedOrange/osu-kps](https://github.com/UnnamedOrange/osu-kps) | — | confirmed | — |  |
| [UnnamedOrange/visfacto](https://github.com/UnnamedOrange/visfacto) | — | confirmed | — |  |
| [veniallc/cell-llm](https://github.com/veniallc/cell-llm) | — | confirmed | — |  |
| [vv111y/git-clipboard](https://github.com/vv111y/git-clipboard) | — | confirmed | — |  |
| [vv111y/zot-tui](https://github.com/vv111y/zot-tui) | — | confirmed | — |  |
| [waefrebeorn/waefrebeorn.github.io](https://github.com/waefrebeorn/waefrebeorn.github.io) | — | confirmed | — |  |
| [whi-tw/.zshrc](https://github.com/whi-tw/.zshrc) | — | confirmed | — |  |
| [whi-tw/bmw-cardata-streaming-poc](https://github.com/whi-tw/bmw-cardata-streaming-poc) | — | confirmed | — |  |
| [whi-tw/cfn-schema](https://github.com/whi-tw/cfn-schema) | — | confirmed | — |  |
| [whi-tw/klipper-adaptive-mesh](https://github.com/whi-tw/klipper-adaptive-mesh) | — | confirmed | — |  |
| [whi-tw/whi.tw](https://github.com/whi-tw/whi.tw) | — | confirmed | — |  |
| [Winter-And-You-Gone/EfficientNet](https://github.com/Winter-And-You-Gone/EfficientNet) | — | confirmed | — |  |
| [wkin-t/claude-copilot-plugin](https://github.com/wkin-t/claude-copilot-plugin) | — | confirmed | — |  |
| [wkin-t/dingtalk-ai-bot](https://github.com/wkin-t/dingtalk-ai-bot) | — | confirmed | — |  |
| [workouse/qr-menu](https://github.com/workouse/qr-menu) | — | confirmed | — |  |
| [xcouturecc/gitblog](https://github.com/xcouturecc/gitblog) | — | confirmed | — |  |
| [xiaochen4097/ArknightsWallpaper](https://github.com/xiaochen4097/ArknightsWallpaper) | — | confirmed | — |  |
| [xiaochen4097/BlockAdobeCheck](https://github.com/xiaochen4097/BlockAdobeCheck) | — | confirmed | — |  |
| [Xiaolong-6/fab-atlas-au](https://github.com/Xiaolong-6/fab-atlas-au) | — | confirmed | — |  |
| [xyzQ2/Virtual-Bid-Portfolio-Optimizer](https://github.com/xyzQ2/Virtual-Bid-Portfolio-Optimizer) | — | confirmed | — |  |
| [YaomoHuanyue/KV260_Medical](https://github.com/YaomoHuanyue/KV260_Medical) | — | confirmed | — |  |
| [YiCChi/rsbuild-plugin-start-server](https://github.com/YiCChi/rsbuild-plugin-start-server) | — | confirmed | — |  |
| [YiCChi/rsbuild-plugin-vanilla-extract](https://github.com/YiCChi/rsbuild-plugin-vanilla-extract) | — | confirmed | — |  |
| [yun1091724578/corin](https://github.com/yun1091724578/corin) | — | confirmed | — |  |
| [yuxiaopeng/hacker-news-best-summarizer](https://github.com/yuxiaopeng/hacker-news-best-summarizer) | — | declared | — |  |
| [yuxiaopeng/hacker-news-summarizer](https://github.com/yuxiaopeng/hacker-news-summarizer) | — | declared | — |  |
| [Zhen-WushuiLingchun/adaptive-toolsmith](https://github.com/Zhen-WushuiLingchun/adaptive-toolsmith) | — | declared | — |  |
| [Zhen-WushuiLingchun/dsh-desktop-GUI](https://github.com/Zhen-WushuiLingchun/dsh-desktop-GUI) | — | declared | — |  |
| [Zhen-WushuiLingchun/dsh-plugin-market](https://github.com/Zhen-WushuiLingchun/dsh-plugin-market) | — | confirmed | — |  |
| [Zhen-WushuiLingchun/dsh-tui](https://github.com/Zhen-WushuiLingchun/dsh-tui) | — | confirmed | — |  |
| [Zhen-WushuiLingchun/dsh-wolfram-bundle](https://github.com/Zhen-WushuiLingchun/dsh-wolfram-bundle) | — | confirmed | — |  |
| [Zhen-WushuiLingchun/lean_visualization](https://github.com/Zhen-WushuiLingchun/lean_visualization) | — | confirmed | — |  |
| [Zhen-WushuiLingchun/mc-lite](https://github.com/Zhen-WushuiLingchun/mc-lite) | — | confirmed | — |  |
| [Zhen-WushuiLingchun/simplest_harness](https://github.com/Zhen-WushuiLingchun/simplest_harness) | — | confirmed | — |  |
| [Zhen-WushuiLingchun/texteye](https://github.com/Zhen-WushuiLingchun/texteye) | — | confirmed | — |  |
| [zhp8341/flink-streaming-platform-web](https://github.com/zhp8341/flink-streaming-platform-web) | — | confirmed | — |  |
| [zhyan0603/SourceFiles](https://github.com/zhyan0603/SourceFiles) | — | confirmed | — |  |
| [ZiningZhu/meeting-summary](https://github.com/ZiningZhu/meeting-summary) | — | confirmed | — |  |
| [ZiningZhu/ZiningZhu.github.io](https://github.com/ZiningZhu/ZiningZhu.github.io) | — | confirmed | — |  |
| [ZZZZzzzzac/Daggerheart-translator](https://github.com/ZZZZzzzzac/Daggerheart-translator) | — | confirmed | — |  |
| [ZZZZzzzzac/DaggerHeart_Character](https://github.com/ZZZZzzzzac/DaggerHeart_Character) | — | confirmed | — |  |
| [ZZZZzzzzac/DaggerHeart_Homebrew](https://github.com/ZZZZzzzzac/DaggerHeart_Homebrew) | — | confirmed | — |  |
| [ZZZZzzzzac/numfi](https://github.com/ZZZZzzzzac/numfi) | — | confirmed | — |  |

## Methodology

Two sweeps on 20 December 2026, about a day after the license was published, via GitHub code search (authenticated, through the official MCP server). First sweep (small hours): `MITNC-1.0 filename:LICENSE` (446 files), `LicenseRef-MITNC-1.0` (2,396 files; first 1,000 returned — monorepos with dozens of manifests, like C+, saturate this query), `"MIT + NO CLAUDE"` (891 files), and `MITNC-1.0` in `README.md` (279), `pyproject.toml` (67), `package.json` (9) and `Cargo.toml` (1); plus repository search for topics `mitnc` / `no-claude` and `mitnc` / `MITNC-1.0` in name and description, and manual additions documented in the press (netdur/cplus). That sweep classified 547 repositories as confirmed (root or nested `LICENSE*` file containing MITNC-1.0), declared (README/manifest/description), or mention-only (news/blog/feed/changelog files — 149, excluded), for 400 adopters. Second sweep (same morning, ~06:36 UTC): the same core queries returned `filename:LICENSE` 798 files, `filename:README.md` 602, `pyproject.toml` 121, `package.json` 33, `Cargo.toml` 1, with broad-query totals of 3,592 (`LicenseRef-MITNC-1.0`) and 2,124 (`"MIT + NO CLAUDE"`). From it, 318 new confirmed adopters (strict `LICENSE*` basename containing MITNC-1.0) and 89 new declared adopters (README/manifest, no confirmed license file in the sweep) were added; the original 400 were retained even where the second sweep missed them, because the code-search index was visibly inconsistent that morning — its reported LICENSE total rose from 502 to 798 during the sweep itself, and spot checks found `LICENSE` files the sweep had missed. Read 807 as a documented floor from those two snapshots, not a registry total; four confirmed adopters added by pull request after the sweeps (DARE, everest-an/mdhub, DieJiJi/license-switch and 8cheh/EAI-Lab, metadata checked 21 December 2026) bring the current total to 811. The license repo itself, nentor/noco-licenses (license templates, not an adopter) and this list are excluded. Repository metadata (stars, description, language) was retrieved for part of the first sweep until GitHub rate-limited the pass (HTTP 429) and was not retrieved for the 407 second-sweep additions; “—” means not retrieved, not zero. Forks could not be excluded for repositories without retrieved metadata, and declared rows were not individually re-read. Private repositories and adopters whose only evidence sits past a code-search cap are not in it. Corrections welcome by pull request — with the `LICENSE` file as evidence.

## License of this list

This list itself is released under **CC0 1.0** (see `LICENSE`) — deliberately not MITNC-1.0, so anyone, including Anthropic, may copy the index; whether the list should itself adopt MITNC-1.0 is the maintainer's call and may change. Project names and descriptions belong to their owners; inclusion is not endorsement, and no project here was tested by this list.

