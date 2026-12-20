# Projects and offline experiments

[Back to Sezer’s profile](README.md)

I build local AI tools, desktop applications and small electronics projects. I work with C++, Rust, Python and TypeScript. I like experiments where I can follow a measurement from the first sensor reading or log entry to the chart that explains it.

**[Try three offline experiments](LABS.md)** · Follow a sign-in alert, find a missing sample in a simulated drive or compare two model runs using saved answers.

## Desktop projects

| Application | How it works | Try it |
| --- | --- | --- |
| [AĞKOR](https://github.com/sezercoder-bot/agkor) | A Qt 6 interface runs a Rust engine on exported sign-in events. | Select the UTC date range and system, then inspect the original source lines. |
| [NOVA Core](https://github.com/sezercoder-bot/nova-core) | The desktop and terminal share C++ text processing functions. SQLite history is optional in the desktop app. | Open a validated evidence file and save or resume the offline checklist. |
| [CANBus Lab](https://github.com/sezercoder-bot/canbus-lab) | A C++ simulator generates fictional drives for a Qt replay window. | Scrub through speed, RPM and temperature at the same instant. |

Each desktop project includes a Debian 13 package build and a Turkish interface. The repositories include English and Turkish instructions.

## Local AI and developer tools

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

## Hands-on labs

Each repository has a Turkish and English guide, a test command and an MIT license.

| Project | First experiment |
| --- | --- |
| [Local AI Benchmark](https://github.com/sezercoder-bot/local-ai-benchmark) | Score the same prompts on two installed Ollama models and compare latency with generation speed. |
| [NOVA Core](https://github.com/sezercoder-bot/nova-core) | Send `Merhaba dünya` to the C++ kernel and find the result in SQLite history. |
| [AĞKOR](https://github.com/sezercoder-bot/agkor) | Run the six-event sample and trace three sign-in and group alerts back to their source lines. |
| [Digital Forensics Lab](https://github.com/sezercoder-bot/digital-forensics-lab) | Verify the sample hashes, then work out how long the user waited before creating a file. |
| [Network Visualizer](https://github.com/sezercoder-bot/network-visualizer) | Filter the sample to ICMP and find the two readings that add up to 128 bytes. |
| [CANBus Lab](https://github.com/sezercoder-bot/canbus-lab) | Simulate a 12-second drive and plot speed, engine RPM and temperature without a vehicle. |
| [Arduino Projects](https://github.com/sezercoder-bot/arduino-projects) | Try a serial sensor, LCD meter or PWM sketch, or analyze the included recording without hardware. |
| [Pi Control Center](https://github.com/sezercoder-bot/pi-control-center) | Watch CPU usage in a local dashboard and export a snapshot from a Pi or Linux laptop. |
| [Linux System Monitor](https://github.com/sezercoder-bot/linux-system-monitor) | Build the Rust monitor offline and compare the five largest processes by resident memory. |
| [Debian Dotfiles](https://github.com/sezercoder-bot/debian-dotfiles) | Preview the titanium and gold Kitty theme before changing your desktop. |

## What I’m exploring next

- **Local inference.** I want to compare response quality across context sizes while keeping the input cases and hardware fixed.
- **Embedded systems.** I’m interested in the difference between a real change in a sensor signal and a short spike. The Arduino examples let me test the filtering logic before using a board.
- **Desktop testing.** I want to compare how the same Qt applications behave on GNOME and Hyprland, including keyboard navigation and display scaling.
