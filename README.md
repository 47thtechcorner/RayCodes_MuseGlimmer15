<div align="center">
  <a href="https://youtu.be/zl8VakOO10Y">
    <img src="https://img.youtube.com/vi/zl8VakOO10Y/0.jpg" alt="Muse Glimmer 1.5 Beats Qwen4 on 4GB Locally?! (Full Setup + Review)">
  </a>
  <h3>📺 <a href="https://youtu.be/zl8VakOO10Y">Watch the full tutorial on YouTube</a></h3>
</div>

# Meta Muse Glimmer 1.5 — Hands-On Developer Workflows

![License](https://img.shields.io/badge/License-Apache%202.0-10B981)
![Parameters](https://img.shields.io/badge/Model-30B%20Dense-0081FB)
![Context](https://img.shields.io/badge/Context-1M%20Tokens-38BDF8)
![Artificial Analysis](https://img.shields.io/badge/AA%20v5.1-31-FFD400)

> Run Meta's open-weight 30B agentic coding model against three practical everyday builds: finishing a starter developer dashboard, turning a website wireframe into working code, and auditing a 271-row personal finance ledger.

## 📊 Production Test Workflows

| Workflow | Capability Tested | Input Artifact | Expected Deliverable |
| :--- | :--- | :--- | :--- |
| Developer Dashboard Builder | Finishes broken app shells with working controls | Starter analytics dashboard page with empty sections | Interactive dark dashboard with live filters and charts |
| Wireframe to Working Website | Reads layout structure and rebuilds clean frontend | Cloud hosting landing page wireframe design | Responsive web page with comparison toggle |
| Personal Finance Leak Finder | Validates spending rows and spots recurring costs | Yearly bank statement with 271 transactions | Live finance dashboard with subscription savings simulator |

## Installation & Setup

> **Memory Note:** The INT4 / Q4_K_M checkpoint requires roughly **22.1 GiB** for weights plus **2.5–3.5 GiB** of runtime buffers before the KV cache. Use a machine or Linux GPU server with sufficient VRAM/RAM for local GGUF execution.

### Step 1: Setup Environment, Download GGUF Weights & Configure

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip llama-cpp-python openai huggingface_hub

hf download meta-models/Muse-Glimmer-1.5-30B-GGUF Muse-Glimmer-1.5-30B-Q4_K_M.gguf --local-dir models/muse-glimmer-1.5

Copy-Item .env.example .env
```

### Step 2: Run Production Pipeline

```powershell
python main.py
```

All generated HTML deliverables and throughput timings are saved directly into `outputs/` alongside `outputs/generation_benchmark_report.md`.

### Optional: Remote OpenAI-Compatible Endpoint (Muse Inference / vLLM)

If you prefer serving on a remote NVIDIA GPU host instead of loading the local GGUF directly, start `muse-inference serve` or `vllm serve meta-models/Muse-Glimmer-1.5-30B` and set `MUSE_API_BASE=http://<your-gpu-host>:8000/v1` in `.env` (always verify the model ID is `1.5-30B`, not the older `Muse-Glimmer-30B` 1.0 checkpoint).

## Practical Use Cases

- 🛠️ **Multi-File App Building** — Complete unfinished dashboards, forms, and admin tools with working interactive state.
- 🖼️ **Design-to-Code Prototyping** — Turn product wireframes or UI captures into clean responsive HTML and CSS variables.
- 💳 **Subscription & Spend Audits** — Parse yearly transaction exports, separate refunds, flag outliers, and simulate monthly cuts.
- 🔎 **Large Repo Navigation** — Analyze multi-file repositories and trace dependencies using up to 1M-token context.
- ⚡ **Tunable Reasoning Depth** — Switch between `low`, `medium`, `high`, and `xhigh` effort modes to balance speed and depth.

## Future Feature Roadmap

- 🌐 **Live Browser Automation** — Connect a Playwright harness to verify multi-step UI workflows end to end.
- 🎬 **Screen-Recording Tutorials** — Feed 30–90s workflow videos to reconstruct timestamped step-by-step guides.
- 📊 **DFlash-2 Speed Sweep** — Benchmark throughput and time-to-first-token with and without speculative drafting.
- 🤝 **Side-by-Side Qwen4 Runner** — Run identical coding tasks against Qwen4-35B-A3B under the same evaluation harness.
- 🧩 **Multi-Agent Parallel Builds** — Coordinate independent UI, API, and test tasks inside a single repo.

---

**Keywords:** meta muse glimmer 1.5, muse glimmer 30b, muse glimmer vs qwen4, qwen4 35b a3b, muse glimmer huggingface, muse glimmer benchmark, llama.cpp, open weight coding agent
