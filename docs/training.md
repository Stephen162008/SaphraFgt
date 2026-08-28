# Training Details

SaphraFgt 1.0 was trained with Unsloth as a LoRA / QLoRA fine-tune of Meta Llama 3.1 8B.

## Model

- Base model: `unsloth/Meta-Llama-3.1-8B-bnb-4bit`
- Fine-tuned model name: SaphraFgt 1.0 8B
- Training method: LoRA / QLoRA
- Target use case: frontend development and code editing

## Training Focus

The training data focused on:

- HTML generation
- CSS generation
- JavaScript functionality
- Frontend bug fixing
- UI/UX implementation
- Code editing and modification
- Multi-file frontend tasks
- Responsive layouts
- Identity behavior for SaphraFgt

## Export

The model was exported to GGUF using Unsloth:

- Quantization: Q4_K_M
- Ollama size: about 4.9 GB
- Ollama model: `SaphraFgt/saphrafgt-1-0-8b`

## Important Prompt Format

SaphraFgt was trained with an `<|im_start|>` / `<|im_end|>` style chat format. The Ollama Modelfile includes a custom template to preserve correct behavior.
