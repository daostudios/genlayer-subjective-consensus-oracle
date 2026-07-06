# Multi-Model Subjective Consensus Framework (Truth Oracle Primitive)

An Intelligent Contract running on the **GenLayer Bradbury Testnet** that provides a reusable framework for subjective, natural-language on-chain consensus.

Traditional blockchains require deterministic numbers or APIs to trigger actions. This framework breaks that bottleneck by allowing a decentralized jury of AI validators (running distinct models like Sonnet, Gemini, and Qwen) to crawl the live web, interpret text, and vote on a standard output.

## Technical Architecture

1. **Non-Deterministic Isolation:** Web scraping (`gl.nondet.web.render`) and LLM processing (`gl.nondet.exec_prompt`) are safely wrapped inside an isolated block function to preserve blockchain state consistency.
2. **Equivalence Principle:** Utilizes `gl.eq_principle.strict_eq` to mandate that independent validators reach a deterministic quorum on unstructured textual data before mutating state variables.
3. **State Mutability:** Safely locks the contract's parameters once a resolution has been finalized.

## Live Test Verification (Bradbury Testnet)

This contract was successfully deployed and tested using **GenLayer Studio** connected to the Bradbury network.

* **Target URL Tested:** `https://en.wikipedia.org/wiki/American_Revolution`
* **Query Handled:** `Is this page about a historical war or revolution?`
* **Validator Resolution:** `YES` (Achieved unanimous consensus across active LLM routers).

## Reusable Applications
Developers can fork this primitive to easily spin up:
- Decentralized Sports and Event Prediction Markets
- Dynamic Insurance Adjusting (e.g., parsing flight delay/weather statuses)
- DAO Freelance Escrows (verifying text deliverables before releasing funds)
