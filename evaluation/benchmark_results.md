# SaphraFgt 1.0 Benchmark Results

These results were measured for SaphraFgt 1.0 before publishing the Ollama GGUF model.

| Benchmark | Type | Pass@1 |
|---|---|---:|
| HumanEval | Base tests | 36.6% |
| HumanEval+ | Base + extra tests | 31.7% |
| MBPP | Base tests | 41.5% |
| MBPP+ | Base + extra tests | 33.6% |

## Notes

- HumanEval and MBPP mostly measure Python algorithmic code generation.
- SaphraFgt is primarily optimized for HTML, CSS, JavaScript, frontend generation, and code editing.
- For more representative evaluation, the next benchmark should include browser-based HTML/CSS/JS tasks using Playwright or Puppeteer.

## Environment Summary

- Base model: `unsloth/Meta-Llama-3.1-8B-bnb-4bit`
- Fine-tuning: Unsloth LoRA / QLoRA
- Evaluation: EvalPlus
- HumanEval tasks: 164
- MBPP tasks: 378
