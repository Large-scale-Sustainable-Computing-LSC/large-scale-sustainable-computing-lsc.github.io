---
title: "Green AI and efficient LLM inference"
subtitle: "Sustainable AI infrastructure"
weight: 10
papers: ["llm-characterisation-ccgrid26", "arkv-ccgrid26", "greenserv-2026", "green-code-ccgrid25", "aging-aware-eenergy25", "dynasplit-2024"]
---
Large language models are expensive to train and to serve, and inference now dominates the energy bill of many AI deployments. We measure, model and reduce the energy footprint of AI workloads, from single GPUs to multi-model serving clusters.

Current topics include:

- **Energy–performance characterisation** of LLM inference across workloads, models and GPU configurations.
- **Memory-efficient serving**, such as adaptive KV cache management for long-context inference under tight memory budgets.
- **Energy-aware model routing**, where each query goes to the smallest model that can answer it well.
- **Early exits and adaptive computation** to cut the cost of LLM-based code generation.
- **Embodied carbon**: managing hardware ageing so the carbon cost of building servers is spread over more useful work.
- **Hardware–software co-design** for energy-aware inference on edge accelerators.
