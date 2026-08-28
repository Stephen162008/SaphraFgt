"""Generate HumanEval+ samples for SaphraFgt using EvalPlus.

Run generation on Windows/Linux where your Unsloth model can load.
Run evaluation in Linux/WSL because EvalPlus uses the Unix `resource` module.

Generation:
    python evaluation/benchmark_saphra.py

Evaluation in WSL/Linux:
    python -m evalplus.evaluate humaneval --samples /mnt/d/Mhira/saphrafgt_humaneval.jsonl
"""

import json
import os
import time
from pathlib import Path

import torch
from unsloth import FastLanguageModel
from peft import PeftModel
from evalplus.data import get_human_eval_plus, write_jsonl

BASE_MODEL = os.getenv("SAPHRA_BASE_MODEL", "unsloth/Meta-Llama-3.1-8B-bnb-4bit")
ADAPTER_PATH = os.getenv("SAPHRA_ADAPTER_PATH", r"D:\Mhira\saphra")
OUTPUT_FILE = os.getenv("SAPHRA_HUMANEVAL_OUTPUT", r"D:\Mhira\saphrafgt_humaneval.jsonl")

MAX_SEQ_LENGTH = int(os.getenv("SAPHRA_MAX_SEQ_LENGTH", "4096"))
MAX_NEW_TOKENS = int(os.getenv("SAPHRA_MAX_NEW_TOKENS", "768"))

SYSTEM_PROMPT = """You are SaphraFgt, a coding assistant.

Solve the programming problem in Python.

Rules:
- Return only valid Python code.
- Do not use markdown.
- Do not explain.
- Do not add comments unless needed.
- Do not include test cases.
- Preserve the required function name and signature.
"""


def build_prompt(problem_prompt: str) -> str:
    return (
        "<|im_start|>system\n"
        + SYSTEM_PROMPT.strip()
        + "<|im_end|>\n"
        + "<|im_start|>user\n"
        + problem_prompt.strip()
        + "\n<|im_end|>\n"
        + "<|im_start|>assistant\n"
    )


def clean_output(text: str) -> str:
    for marker in ["<|im_end|>", "<|im_start|>user", "<|im_start|>system", "<|im_start|>assistant"]:
        if marker in text:
            text = text.split(marker)[0]
    text = text.strip()
    if text.startswith("```python"):
        text = text[len("```python"):].strip()
    elif text.startswith("```"):
        text = text[len("```"):].strip()
    if text.endswith("```"):
        text = text[:-3].strip()
    return text.strip()


def main() -> None:
    print("Loading model...")
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=BASE_MODEL,
        max_seq_length=MAX_SEQ_LENGTH,
        dtype=None,
        load_in_4bit=True,
    )
    model = PeftModel.from_pretrained(model, ADAPTER_PATH)
    FastLanguageModel.for_inference(model)

    problems = get_human_eval_plus()
    task_ids = list(problems.keys())
    print(f"Total HumanEval+ tasks: {len(task_ids)}")
    print(f"Output file: {OUTPUT_FILE}")

    output_path = Path(OUTPUT_FILE)
    existing = {}
    if output_path.exists():
        with output_path.open("r", encoding="utf-8") as f:
            for line in f:
                try:
                    row = json.loads(line)
                    existing[row["task_id"]] = row
                except Exception:
                    pass
        print(f"Found existing saved tasks: {len(existing)}")

    samples = [existing[task_id] for task_id in task_ids if task_id in existing]
    start_time = time.time()

    for index, task_id in enumerate(task_ids, start=1):
        if task_id in existing:
            print(f"[{index}/{len(task_ids)}] {task_id} - already done")
            continue

        problem = problems[task_id]
        prompt = build_prompt(problem["prompt"])
        print(f"\n[{index}/{len(task_ids)}] {task_id}")
        inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

        with torch.no_grad():
            output_ids = model.generate(
                **inputs,
                max_new_tokens=MAX_NEW_TOKENS,
                do_sample=False,
                repetition_penalty=1.05,
                pad_token_id=tokenizer.eos_token_id,
            )

        generated_ids = output_ids[0][inputs["input_ids"].shape[-1]:]
        raw_output = tokenizer.decode(generated_ids, skip_special_tokens=False)
        solution = clean_output(raw_output)

        if not solution.startswith(problem["prompt"]):
            solution = problem["prompt"] + solution

        sample = {"task_id": task_id, "solution": solution}
        samples.append(sample)
        write_jsonl(OUTPUT_FILE, samples)

        elapsed = (time.time() - start_time) / 60
        done_now = len(samples)
        eta = elapsed / max(done_now, 1) * (len(task_ids) - done_now)
        print(f"Generated {len(solution)} characters")
        print(f"Elapsed: {elapsed:.1f} min | ETA: {eta:.1f} min")

    print("\nGENERATION COMPLETE")
    print(f"Samples written to: {OUTPUT_FILE}")
    print(f'Now evaluate with: python -m evalplus.evaluate humaneval --samples "{OUTPUT_FILE}"')


if __name__ == "__main__":
    main()
