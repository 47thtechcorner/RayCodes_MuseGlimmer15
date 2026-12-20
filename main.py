"""Meta Muse Glimmer 1.5 — 3-Workflow Production Pipeline."""

from __future__ import annotations

import os
import re
import time
from pathlib import Path

from llama_cpp import Llama  # pyright: ignore
from openai import OpenAI  # pyright: ignore

ROOT = Path(__file__).resolve().parent
INPUTS_DIR = ROOT / "inputs"
OUTPUTS_DIR = ROOT / "outputs"
REPORT_PATH = OUTPUTS_DIR / "generation_benchmark_report.md"

GGUF_PATH = ROOT / os.getenv("MUSE_GGUF_PATH", "models/muse-glimmer-1.5/Muse-Glimmer-1.5-30B-Q4_K_M.gguf")
N_CTX = int(os.getenv("MUSE_CTX", "8192"))
N_GPU_LAYERS = int(os.getenv("MUSE_GPU_LAYERS", "-1"))

API_BASE = os.getenv("MUSE_API_BASE", "").strip()
API_KEY = os.getenv("MUSE_API_KEY", "local-dev-key")
MODEL_ID = os.getenv("MUSE_MODEL_ID", "meta-models/Muse-Glimmer-1.5-30B")
REASONING_EFFORT = os.getenv("MUSE_REASONING_EFFORT", "medium")


def verify_runtime() -> tuple[str, object]:
    """Initialize local GGUF via llama.cpp or optional OpenAI-compatible endpoint."""
    if API_BASE:
        if "1.5" not in MODEL_ID and "glimmer_1_5" not in MODEL_ID:
            raise RuntimeError(f"Unexpected model ID '{MODEL_ID}'. Expected Muse Glimmer 1.5.")
        client = OpenAI(base_url=API_BASE, api_key=API_KEY)
        client.models.list()
        return "openai", client

    if not GGUF_PATH.exists() or GGUF_PATH.stat().st_size < 1024 * 1024:
        raise FileNotFoundError(
            f"Valid GGUF weights not found at {GGUF_PATH}. "
            "Run the 'hf download' command in README.md first."
        )
    llm = Llama(model_path=str(GGUF_PATH), n_ctx=N_CTX, n_gpu_layers=N_GPU_LAYERS, verbose=False)
    return "gguf", llm


def strip_code_fences(text: str) -> str:
    """Return raw HTML when the model wraps output in markdown fences."""
    match = re.search(r"```(?:html)?\s*(<!DOCTYPE html.*?)```", text, re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else text.strip()


def run_completion(runtime: tuple[str, object], prompt: str, context_text: str) -> tuple[str, int, float]:
    """Execute one dynamic model request and return (text, completion_tokens, seconds)."""
    mode, engine = runtime
    messages = [
        {
            "role": "system",
            "content": (
                "You are an autonomous senior frontend engineer. "
                "Return a complete, self-contained HTML file with real working JS and CSS."
            ),
        },
        {"role": "user", "content": f"{prompt}\n\nSOURCE INPUT:\n{context_text}"},
    ]
    start = time.perf_counter()
    if mode == "openai":
        response = engine.chat.completions.create(  # type: ignore[attr-defined]
            model=MODEL_ID,
            messages=messages,
            extra_body={"reasoning_effort": REASONING_EFFORT},
            temperature=0.2,
        )
        content = response.choices[0].message.content or ""
        tokens = getattr(response.usage, "completion_tokens", 0) or max(1, len(content) // 4)
    else:
        response = engine.create_chat_completion(messages=messages, temperature=0.2, max_tokens=4096)  # type: ignore[attr-defined]
        content = response["choices"][0]["message"]["content"] or ""
        tokens = response.get("usage", {}).get("completion_tokens", 0) or max(1, len(content) // 4)
    elapsed = time.perf_counter() - start
    return strip_code_fences(content), int(tokens), elapsed


def task_1_developer_dashboard(runtime: tuple[str, object]) -> dict:
    """Complete the starter developer analytics dashboard into a working HTML app."""
    src = INPUTS_DIR / "1_developer_dashboard_starter.html"
    if not src.exists():
        raise FileNotFoundError(f"Missing input artifact: {src}")
    prompt = (
        "Complete this starter developer analytics dashboard into a polished dark-mode "
        "single-file HTML app with working sidebar tabs, KPI cards, interactive SVG usage charts, "
        "date range toggles, recent deployments, searchable project table, and functional settings."
    )
    html, tokens, elapsed = run_completion(runtime, prompt, src.read_text(encoding="utf-8"))
    out = OUTPUTS_DIR / "1_developer_dashboard.html"
    out.write_text(html, encoding="utf-8")
    return {"task": "Developer Dashboard", "deliverable": out.name, "tokens": tokens, "time": elapsed}


def task_2_screenshot_to_code(runtime: tuple[str, object]) -> dict:
    """Recreate the reference SaaS layout as a responsive HTML page."""
    src = INPUTS_DIR / "2_screenshot_to_code_reference.svg"
    if not src.exists():
        raise FileNotFoundError(f"Missing input artifact: {src}")
    prompt = (
        "Recreate the attached landing-page design as a working responsive single-file HTML page "
        "using semantic elements, CSS variables, and a toggle to compare the original reference."
    )
    html, tokens, elapsed = run_completion(runtime, prompt, src.read_text(encoding="utf-8"))
    out = OUTPUTS_DIR / "2_screenshot_to_code.html"
    out.write_text(html, encoding="utf-8")
    return {"task": "Screenshot-to-Code", "deliverable": out.name, "tokens": tokens, "time": elapsed}


def task_3_finance_dashboard(runtime: tuple[str, object]) -> dict:
    """Build a personal finance dashboard with Keep/Revert/Cancel simulator from 271 CSV rows."""
    src = INPUTS_DIR / "3_finance_transactions_271.csv"
    if not src.exists():
        raise FileNotFoundError(f"Missing input artifact: {src}")
    prompt = (
        "Build a self-contained personal finance dashboard HTML app from this 271-row CSV. "
        "Validate rows, handle refunds separately, flag unusual expenses, detect recurring "
        "subscriptions with a live Keep/Revert/Cancel simulator, search/filter, and CSV export."
    )
    html, tokens, elapsed = run_completion(runtime, prompt, src.read_text(encoding="utf-8"))
    out = OUTPUTS_DIR / "3_finance_dashboard.html"
    out.write_text(html, encoding="utf-8")
    return {"task": "271-Row Finance Dashboard", "deliverable": out.name, "tokens": tokens, "time": elapsed}


def update_benchmark_report(results: list[dict]) -> None:
    """Write modality-matched throughput metrics dynamically to outputs/generation_benchmark_report.md."""
    lines = [
        "# Generation Benchmark Report — Meta Muse Glimmer 1.5",
        "",
        "| Task | Deliverable | Tokens Generated | Time (sec) | Speed (tok/s) | Model Memory Footprint |",
        "| :--- | :--- | ---: | ---: | ---: | :--- |",
    ]
    for r in results:
        speed = r["tokens"] / r["time"] if r["time"] > 0 else 0.0
        lines.append(
            f"| {r['task']} | `{r['deliverable']}` | {r['tokens']:,} | {r['time']:.2f} | "
            f"{speed:.1f} | GGUF Q4_K_M (VRAM + RAM Offload) |"
        )
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


TASKS = [
    task_1_developer_dashboard,
    task_2_screenshot_to_code,
    task_3_finance_dashboard,
]


def main() -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    runtime = verify_runtime()
    results = [task_fn(runtime) for task_fn in TASKS]
    update_benchmark_report(results)
    print(f"Completed {len(results)} workflows. Report saved to {REPORT_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
