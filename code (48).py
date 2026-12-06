"""
translation/adapter_hub.py — Load Pre-Trained Adapters from AdapterHub
Uses adapter-transformers ONLY. Do NOT mix with peft in same file.

Adapter-Transformers is a fork of Transformers with AdapterHub.
PEFT is Hugging Face's PEFT library with LoRA.
They are DIFFERENT adapter systems. Pick one:
    - PEFT LoRA: Train new adapters (train_adapter.py) — Use for Memory City bridges
    - Adapter-Transformers: Load pre-trained AdapterHub adapters — Use for loading existing adapters

This file is Adapter-Transformers only.
"""

try:
    from transformers import AutoModelWithHeads, AutoTokenizer
    HAS_ADAPTER_TRANSFORMERS = True
except ImportError:
    HAS_ADAPTER_TRANSFORMERS = False

def check_adapter_transformers():
    if not HAS_ADAPTER_TRANSFORMERS:
        raise ImportError(
            "adapter-transformers not installed. pip install adapter-transformers\n"
            "For PEFT LoRA (Memory City bridges), use train_adapter.py instead."
        )

def load_adapter_hub_adapter(base_model: str, adapter_name: str):
    """
    Load pre-trained adapter from AdapterHub.
    Example: AdapterHub has adapters for sentiment, NER, etc.
    For Memory City, you would upload your bridge adapters to AdapterHub,
    then load them here.
    """
    check_adapter_transformers()
    tokenizer = AutoTokenizer.from_pretrained(base_model)
    model = AutoModelWithHeads.from_pretrained(base_model)
    # Load adapter from AdapterHub
    # Example: model.load_adapter(adapter_name)
    # In real code: model.load_adapter("sentiment/sst-2@ukp")
    print(f"Loading adapter '{adapter_name}' from AdapterHub on base '{base_model}'")
    print("  (Demo: Uncomment model.load_adapter() in file to run real load)")
    # model.load_adapter(adapter_name)
    # model.set_active_adapters(adapter_name)
    return model, tokenizer

if __name__ == "__main__":
    print("=== AdapterHub Loader ===")
    print("This file is for loading pre-trained AdapterHub adapters.")
    print("For training new Memory City bridge adapters, use train_adapter.py (PEFT LoRA).")
    print("For game mock (no HF), use translation_engine.py.")
    try:
        model, tokenizer = load_adapter_hub_adapter(
            base_model="bert-base-uncased",
            adapter_name="sentiment/sst-2@ukp",
        )
        print("Loaded (demo)")
    except ImportError as e:
        print(f"  Not installed: {e}")