# Hello, I’m CMain4 👋

I build Python tools for running and exploring language models on my own machine. I’m interested in the work that turns a model into a usable application: making the first launch simple, keeping conversations available, and giving people control over what an assistant can do.

I like projects where I can see the whole system, from the terminal command that starts it to the file where it saves its state. A small tool with clear behavior is something I can come back to, understand again, and improve.

## What I’ve built

### [Local Ollama Assistant](https://github.com/sezercoder-bot/local-ollama-agent)

A local-first Python assistant powered by Ollama. It includes a terminal chat interface built with Textual and an optional PySide6 desktop interface. The terminal streams responses and keeps searchable conversation history on the machine. The coding mode uses explicit workspace permissions and asks for approval before running supported commands.

Building it brought together three things I enjoy: connecting a model to an application, designing an interface for everyday use, and making the boundaries of an automated tool visible. I’m especially interested in the decisions underneath the interface, like where settings live, what happens when a response is interrupted, and how each entry point exposes a different set of capabilities.

### [Local AI Tools](https://github.com/sezercoder-bot/local-ai-tools)

I use Python, Go and TypeScript to build tools for working with local models. The CLI can compare responses, evaluate prompts and search local documents. I also expose 40 Python tools through MCP and a tool-calling runner. The web playground supports English and Turkish.

Try the coding profile from the repository root with Python 3.10 or newer. This lists the available tool schemas and reads the project introduction offline.

```sh
python3 packages/py-tools/agent_runner.py --profile coding --list-tools
python3 packages/py-tools/agent_runner.py --profile coding --call-tool doc_read --args '{"path":"README.md","max_lines":8}'
```

### Explore by task

| I want to… | Start here | First thing to try |
| --- | --- | --- |
| Chat with an installed model | [Local Ollama Assistant](https://github.com/sezercoder-bot/local-ollama-agent) | Start a terminal chat and search its local history. |
| Give a small model a focused tool set | [Local AI Tools](https://github.com/sezercoder-bot/local-ai-tools) | Compare the `minimal` and `coding` profiles. |
| Compare local models | [Ollama Models](https://github.com/sezercoder-bot/ollama-models) | Match exact model tags to your inventory and time a shared prompt. |
| Make a review repeatable | [Agent Skills](https://github.com/sezercoder-bot/agent-skills) | Pick a Turkish or English workflow and apply it to a small diff. |
| Investigate a missing process | [The Missing Process](https://github.com/sezercoder-bot/rootkit-detection-education) | Compare the timestamps and source scopes in the fictional records. |
| Evaluate an assistant's actions | [Prompt Injection Prevention](https://github.com/sezercoder-bot/prompt-injection-prevention-education) | Check whether a correct meeting summary came with an unintended calendar change. |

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

## What I want to explore next

### A repeatable comparison for local models

I want to run the same prompts across several models and record the settings, time to first response, total response time, and examples of the answers. The comparison I’m interested in is practical: which model handles a specific everyday task well on the hardware I already have?

### A small terminal tool in Rust

I’d like to build a command-line utility that reads a folder of benchmark results and summarizes them as a table. It would give me a concrete way to learn about ownership, file I/O, and error handling while making the model experiments easier to revisit.

### More reusable agent skills

I’m collecting workflows for tasks such as code review and coordinating coding agents. I want each skill to describe what it needs, what it produces, and how to check its work so it can be adapted to another project.
