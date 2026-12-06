"""
translation/train_adapter.py — Train Adapter (LoRA) for One Bridge
Uses PEFT LoRA ONLY. Do NOT mix with adapter-transformers in same file.

Repo: huggingface/peft + huggingface/transformers
Base: facebook/nllb-200-distilled-600M (Multilingual, 200 languages)
Task: SEQ_2_SEQ_LM (Translation)

Strength = lora_alpha / r
  lora_alpha=32, r=16 -> Strength 2.0 (Strong adapter, influences output more)
  lora_alpha=8, r=16 -> Strength 0.5 (Weak adapter, influences less)

Quality = Translation correctness, measured by BLEU / COMET on validation set.
  High Quality = High BLEU = Correct translation.
"""

# This file requires HF libraries. If not installed, functions raise ImportError with clear message.
# For game mock (no HF), use translation_engine.py instead.

try:
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, TrainingArguments, Trainer
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
    HAS_HF = True
except ImportError:
    HAS_HF = False

def check_hf():
    if not HAS_HF:
        raise ImportError(
            "HF libraries not installed. Install: pip install transformers peft torch datasets\n"
            "For game mock (no HF), use translation_engine.py instead."
        )

def train_bridge_adapter(
    bridge_name: str,
    direction: str,
    dataset_path: str = None,
    base_model: str = "facebook/nllb-200-distilled-600M",
    r: int = 16,
    lora_alpha: int = 32,
    output_dir: str = None,
) -> dict:
    """
    Train one LoRA adapter for one bridge + direction.
    Example: bridge6_source-to = Chemical -> Conceptual for Source

    Args:
      bridge_name: e.g., "bridge6_source"
      direction: "to" (Chemical->Conceptual) or "from" (Conceptual->Chemical)
      dataset_path: JSONL with {"chemical": "...", "conceptual": "..."} pairs
      base_model: Frozen base model
      r: LoRA rank (1-5% params)
      lora_alpha: LoRA scaling (Strength = alpha / r)
    """
    check_hf()
    output_dir = output_dir or f"adapters/{bridge_name}-{direction}"

    print(f"=== Training Adapter: {bridge_name}-{direction} ===")
    print(f"  Base (Frozen): {base_model}")
    print(f"  LoRA: r={r}, alpha={lora_alpha}, Strength (alpha/r) = {lora_alpha / r:.1f}")
    print(f"  Dataset: {dataset_path or 'Demo dataset (synthetic)'}")
    print(f"  Output: {output_dir}")

    # Load base (frozen)
    tokenizer = AutoTokenizer.from_pretrained(base_model)
    model = AutoModelForSeq2SeqLM.from_pretrained(base_model)

    # LoRA config — Train only attention projections (q,k,v,o)
    # For NLLB-200, this covers encoder + decoder attention.
    # Full LoRA: ["q_proj", "k_proj", "v_proj", "o_proj"]
    # Partial LoRA (faster): ["q_proj", "v_proj"] — valid, but less expressive
    lora_config = LoraConfig(
        r=r,
        lora_alpha=lora_alpha,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
        lora_dropout=0.05,
        bias="none",
        task_type="SEQ_2_SEQ_LM",
    )
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()  # Should be ~1-3% trainable

    # Load dataset
    # In real training, dataset is JSONL with chemical/conceptual pairs:
    #   {"chemical": "Ca2+ 70, Glutamate 80, Dopamine 60", "conceptual": "This matters, I'm taking it in deeply"}
    #   {"chemical": "Ca2+ 30, Glutamate 20", "conceptual": "This is background noise"}
    # For demo, we create synthetic dataset if no path given.
    if dataset_path is None:
        print("  Using synthetic demo dataset (10 pairs) — For real training, provide dataset_path")
        # Demo: 10 synthetic pairs
        demo_pairs = [
            {"chemical": "Ca2+ 70, Dopamine 60", "conceptual": "This matters deeply"},
            {"chemical": "Ca2+ 40, Dopamine 30", "conceptual": "This is background"},
        ] * 5
        print(f"  Demo pairs: {len(demo_pairs)}")
        # In real code, you would:
        #   from datasets import load_dataset
        #   dataset = load_dataset("json", data_files=dataset_path)
        #   tokenized = dataset.map(lambda x: tokenize(x))
        #   trainer = Trainer(model=model, args=training_args, train_dataset=tokenized)
        #   trainer.train()
        #   model.save_pretrained(output_dir)
        print(f"  (Demo: Skipping actual training, would train on {len(demo_pairs)} pairs)")
        print(f"  (Demo: Would save to {output_dir})")
        return {
            "bridge": bridge_name,
            "direction": direction,
            "output_dir": output_dir,
            "r": r,
            "lora_alpha": lora_alpha,
            "strength": lora_alpha / r,
            "status": "Demo — No real training, provide dataset for real training",
        }
    else:
        # Real training path (uncomment when dataset ready)
        # from datasets import load_dataset
        # dataset = load_dataset("json", data_files=dataset_path)
        # training_args = TrainingArguments(output_dir=output_dir, per_device_train_batch_size=8, num_train_epochs=3)
        # trainer = Trainer(model=model, args=training_args, train_dataset=dataset["train"])
        # trainer.train()
        # model.save_pretrained(output_dir)
        print(f"  Real training on {dataset_path} — (Code ready, uncomment Trainer in file)")
        return {
            "bridge": bridge_name,
            "direction": direction,
            "output_dir": output_dir,
            "r": r,
            "lora_alpha": lora_alpha,
            "strength": lora_alpha / r,
            "status": "Ready — Trainer code in file, uncomment to run",
        }

def train_all_bridges(dataset_dir: str = "data/") -> list[dict]:
    """Train all 12 bridge adapters (6 bridges x 2 directions)."""
    bridges = [
        "bridge1_encoding",
        "bridge2_consolidation",
        "bridge3_retrieval",
        "bridge4_dopamine",
        "bridge5_cortisol",
        "bridge6_source",
    ]
    results = []
    for bridge in bridges:
        for direction in ["to", "from"]:
            result = train_bridge_adapter(
                bridge_name=bridge,
                direction=direction,
                dataset_path=None,  # Demo mode
            )
            results.append(result)
    return results

def load_adapter(base_model: str, adapter_path: str):
    """
    Load trained adapter on top of frozen base.
    This is how you use a trained bridge adapter for translation.
    """
    check_hf()
    from peft import PeftModel
    base = AutoModelForSeq2SeqLM.from_pretrained(base_model)
    model = PeftModel.from_pretrained(base, adapter_path)
    return model

if __name__ == "__main__":
    print("=== Train One Adapter (Demo) ===")
    result = train_bridge_adapter(
        bridge_name="bridge6_source",
        direction="to",
        dataset_path=None,  # Demo
    )
    print(f"\nResult: {result}")

    print("\n=== Train All 12 Bridge Adapters (Demo) ===")
    # Uncomment to train all (demo mode, fast)
    # results = train_all_bridges()
    # print(f"Trained {len(results)} adapters")
    print("  (Skipped for demo — Uncomment train_all_bridges() in file to run)")
    print("\nNote: For real HF translation, use load_adapter() + model.generate()")
    print("For game mock (no HF), use translation_engine.py")