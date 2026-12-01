# Hello, I’m CMain4 👋

I build Python tools for running and exploring language models on my own machine. I’m interested in the work that turns a model into a usable application: making the first launch simple, keeping conversations available, and giving people control over what an assistant can do.

I like projects where I can see the whole system, from the terminal command that starts it to the file where it saves its state. A small tool with clear behavior is something I can come back to, understand again, and improve.

## What I’ve built

### [Local Ollama Assistant](https://github.com/sezercoder-bot/local-ollama-agent)

A local-first Python assistant powered by Ollama. It includes a terminal chat interface built with Textual and an optional PySide6 desktop interface. The terminal streams responses and keeps searchable conversation history on the machine. The coding mode uses explicit workspace permissions and asks for approval before running supported commands.

Building it brought together three things I enjoy: connecting a model to an application, designing an interface for everyday use, and making the boundaries of an automated tool visible. I’m especially interested in the decisions underneath the interface, like where settings live, what happens when a response is interrupted, and how each entry point exposes a different set of capabilities.

### [Local AI & AI Tools (`local-ai-tools`)](https://github.com/sezercoder-bot/local-ai-tools)

A hybrid (**Python + Go + TypeScript**) toolkit of **50+ zero-dependency AI tools** adapted for small and medium local models (7B–32B). It combines standalone CLI utilities (`inventory`, `compare`, `run`, `ask`, `search`, `csv-check`, `eval`) with 40 local-model-friendly agent tools — including remote local-LLM control (`llm_health`, `llm_models`, `llm_running`, `llm_unload`, `llm_chat`), offline Context7-style doc indexing, Serena-style symbol navigation, Repomix bundling, Sequential Thinking, Git inspection, web/API reading, CSV/JSON/SQLite analysis, local memory, and token budgeting — exposed through an **MCP stdio server**, an **Ollama / OpenAI-compatible tool runner**, an interactive **EN/TR Web Playground**, and a **token-protected Remote Control Gateway** (`make remote`). Browse the full [Tools & Agent Catalog](https://github.com/sezercoder-bot/local-ai-tools/blob/main/TOOLS_CATALOG.md).

## What I’m interested in

- **Local AI.** Running models on ordinary hardware and understanding how model size, quantization, and context affect the experience.
- **Developer tools.** Terminal interfaces, small utilities, and workflows that make a repeated task easier to inspect and repeat.
- **Software quality.** Clear failure messages, useful tests, reproducible examples, and documentation that helps someone run a project for the first time.
- **Systems programming.** Understanding memory, resource use, concurrency, and the trade-offs that become visible when a tool has to run on a real machine.

## Programming languages I like and want to explore

| Language | What interests me |
| --- | --- |
| **Python** | I’ve used it to build the Local Ollama Assistant. I like how quickly I can move from a small experiment to a tool with an interface and persistent state. |
| **C** | Learning what memory, data layout, and resource management look like when the program handles them directly. |
| **C++** | Exploring how libraries and abstractions can coexist with control over performance. |
| **Rust** | Seeing how ownership and the type system shape the design of command-line tools and concurrent programs. |
| **Java** | Understanding how JVM applications are organized and maintained as they grow. |
| **C#** | Exploring the .NET ecosystem and how it supports desktop applications and developer tools. |

## Projects I’m thinking about

### A repeatable comparison for local models

I want to run the same prompts across several models and record the settings, time to first response, total response time, and examples of the answers. The comparison I’m interested in is practical: which model handles a specific everyday task well on the hardware I already have?

### A small terminal tool in Rust

I’d like to build a command-line utility that reads a folder of benchmark results and summarizes them as a table. It would give me a concrete way to learn about ownership, file I/O, and error handling while making the model experiments easier to revisit.

### A library of reusable agent skills

I’m collecting workflows for tasks such as code review and coordinating coding agents. I want each skill to describe what it needs, what it produces, and how to check its work so it can be adapted to another project.

## Explore my repositories

- [Local AI & AI Tools](https://github.com/sezercoder-bot/local-ai-tools) is a hybrid Python + Go + TypeScript collection of 40+ local-model-friendly AI tools, an MCP stdio server, an Ollama/llama.cpp tool runner, and an EN/TR Web Playground.
- [Ollama Models](https://github.com/sezercoder-bot/ollama-models) is a snapshot of the model tags in my local Ollama installation.
- [Agent Skills](https://github.com/sezercoder-bot/agent-skills) contains Turkish-language workflows for code review and coordinating coding agents.

- [Rootkit Detection Education](https://github.com/sezercoder-bot/rootkit-detection-education) uses fictional Linux process records to practice recognizing possible signs of a rootkit and checking them against independent evidence.
- [Prompt Injection Prevention Education](https://github.com/sezercoder-bot/prompt-injection-prevention-education) uses harmless examples to practice recognizing prompt injection and limiting its impact in AI applications.

Bu iki eğitim projesini, rootkit belirtilerini tespit etmeyi ve yapay zekâ uygulamalarında prompt enjeksiyonunun etkisini önlemeyi öğretmek için hazırlıyorum. İçerikler Türkçe ve İngilizce.
