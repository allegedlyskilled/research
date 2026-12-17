The Model Context Protocol (MCP) is an open protocol for connecting AI applications to tools and data sources through servers. This topic covers the protocol, the servers and clients that implement it, and its security model.

## Key points

- Anthropic open-sourced MCP on 25 November 2024. It is a client-host-server protocol over JSON-RPC: each client in the host app connects to one server, and servers offer resources, tools and prompts. ([Dec 2026 report](Model-Context-Protocol-Report-Dec-2026.md))
- Since December 2025 MCP has sat in the Linux Foundation's Agentic AI Foundation. Its maintainers still decide the protocol; the foundation's board handles budget and strategy. ([Dec 2026 report](Model-Context-Protocol-Report-Dec-2026.md))
- The project reported more than 10,000 servers and 97 million monthly SDK downloads in December 2025, with support in Claude, ChatGPT, Cursor, Gemini, Microsoft Copilot and VS Code. These are its own figures. ([Dec 2026 report](Model-Context-Protocol-Report-Dec-2026.md))
- Google's A2A, for agent-to-agent communication, is presented as complementary to MCP. The run found no confirmed competitor. ([Dec 2026 report](Model-Context-Protocol-Report-Dec-2026.md))
- The 2026-07-28 spec deprecates sampling and roots. ([Dec 2026 report](Model-Context-Protocol-Report-Dec-2026.md))

## Open questions

- How do clients keep many MCP servers from crowding the model's context?
- What are the common security failures in MCP servers?
- What are the main documented security risks for agents and MCP (prompt injection through tool outputs, over-broad OAuth or tool permissions, malicious or rug-pulled servers), and what mitigations does the spec now require?
- Which personal agent products can consumers actually use today, and what can they do on their own?
- How reliable are agents on real multi-step tasks outside benchmarks, and how far does METR's time horizon translate to production success rates?
- Is any real competitor to MCP gaining ground for tool and data connectivity, or has the ecosystem settled on MCP plus complementary protocols such as A2A?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-16 | [Model Context Protocol Report Dec 2026](Model-Context-Protocol-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
