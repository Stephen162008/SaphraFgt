# SaphraFgt 1.0 8B

SaphraFgt 1.0 8B is a fine-tuned Meta Llama 3.1 8B coding model developed by **Seelam Reuben Stephen**. It is optimized for frontend development, code generation, bug fixing, UI/UX implementation, code completion, and intelligent code editing while running efficiently with Ollama.

> Ollama model: `SaphraFgt/saphrafgt-1-0-8b`

## Quick Start 

```bash this runs model:
ollama run SaphraFgt/saphrafgt-1-0-8b
```

Example prompts:

```text
who are you?
```

```text
Create a responsive HTML CSS JS landing page for an AI coding agent.
```

```text
Fix this JavaScript bug and keep existing IDs/classes.
```

## What SaphraFgt is good at

- Complete HTML, CSS, and JavaScript generation
- Frontend bug fixing and debugging
- Responsive website development
- UI/UX component generation
- Code completion and code editing
- Code refactoring and optimization
- Landing pages, dashboards, portfolios, and e-commerce interfaces
- Clean, readable, and maintainable frontend code

## Benchmarks

These results were measured with EvalPlus using the SaphraFgt 1.0 LoRA model before Ollama export.

| Benchmark | Pass@1 |
|---|---:|
| HumanEval | 36.6% |
| HumanEval+ | 31.7% |
| MBPP | 41.5% |
| MBPP+ | 33.6% |

![Benchmark comparison](benchmarks/benchmark.png)

## Model details

| Item | Value |
|---|---|
| Base model | `unsloth/Meta-Llama-3.1-8B-bnb-4bit` |
| Fine-tuning method | LoRA / QLoRA with Unsloth |
| Ollama format | GGUF Q4_K_M |
| Size on Ollama | About 4.9 GB |
| Input | Text |
| Focus | Frontend coding and code editing |
| Creator | Seelam Reuben Stephen |

## Local Ollama import

The public model can be used directly:

```bash
ollama run SaphraFgt/saphrafgt-1-0-8b
```

If you have the GGUF file locally, place it next to `ollama/Modelfile` and run:

```bash
cd ollama
ollama create saphrafgt:1.0 -f Modelfile
ollama run saphrafgt:1.0
```

## Repository structure

```text
SaphraFgt/
├── README.md
├── LICENSE
├── .gitignore
├── benchmarks/
│   ├── benchmark.png
│   ├── humaneval.png
│   └── mbpp.png
├── examples/
│   ├── ecommerce.html
│   ├── dashboard.html
│   └── landing-page.html
├── evaluation/
│   ├── benchmark_saphra.py
│   ├── benchmark_saphra_mbpp.py
│   └── benchmark_results.md
├── docs/
│   ├── training.md
│   ├── datasets.md
│   └── roadmap.md
└── ollama/
    └── Modelfile
```

## Example output areas

The `examples/` folder contains sample frontend projects that can be used to test or demonstrate the model's intended use cases:

- `landing-page.html` — AI coding agent landing page
- `dashboard.html` — responsive analytics dashboard
- `ecommerce.html` — product grid with cart interactions

## Limitations

- HumanEval and MBPP mostly test Python algorithmic coding, not frontend specialization.
- The model is best evaluated on HTML/CSS/JavaScript generation, frontend editing, and browser-based functional tests.
- The repository does not include the GGUF model file because GitHub has file size limits. Use the Ollama model page for distribution.

## Roadmap

- Improve frontend benchmark coverage with Playwright tests
- Add React, TypeScript, and Tailwind-focused training examples
- Add code-editing and bug-fixing evaluation tasks
- Release SaphraFgt 1.1 with stronger frontend instruction following

## License

The scripts, examples, and documentation in this repository are released under the MIT License. Model weights are subject to the license terms of the upstream base model and Ollama distribution terms.
