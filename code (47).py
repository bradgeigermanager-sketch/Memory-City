"""
translation/hf_translation.py — Real HF Translation (Not Mock)
Uses transformers + peft to translate Chemical <-> Conceptual with real model.

MOCK vs REAL:
  translation_engine.py = Mock (models Quality, not text) — Use for game logic, tests, no HF needed
  hf_translation.py = Real (uses HF model.generate()) — Use for real translation, needs HF + torch

Do NOT mix mock and real in same quest. Pick one.
"""

try:
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
    from peft import PeftModel
    HAS_HF = True
except ImportError:
    HAS_HF = False

def check_hf():
    if not HAS_HF:
        raise ImportError(
            "HF not installed. pip install transformers peft torch\n"
            "For mock (no HF), use translation_engine.py"
        )

class HFTranslator:
    """
    Real HF Translator: Base (NLLB-200) + Adapter (LoRA) -> Translation
    Example: Chemical text -> Conceptual text via Bridge 6 adapter
    """

    def __init__(self, base_model: str = "facebook/nllb-200-distilled-600M", adapter_path: str = None):
        check_hf()
        self.base_model = base_model
        self.adapter_path = adapter_path
        self.tokenizer = AutoTokenizer.from_pretrained(base_model)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(base_model)
        if adapter_path:
            self.model = PeftModel.from_pretrained(self.model, adapter_path)
            print(f"Loaded adapter: {adapter_path} on base: {base_model}")
        else:
            print(f"Loaded base only (no adapter): {base_model} — Translation will be generic, not bridge-specific")

    def translate(self, text: str, src_lang: str = "eng_Latn", tgt_lang: str = "fra_Latn") -> str:
        """
        Real HF translation: Tokenize -> Generate -> Decode
        For Memory City: src_lang = Chemical, tgt_lang = Conceptual
        In NLLB-200, languages are codes like eng_Latn, fra_Latn, etc.
        For Memory City, we use eng_Latn for both, but adapter makes it bridge-specific.
        """
        # NLLB-200 requires forced BOS token for target language
        # In real code, tokenizer.src_lang = src_lang, tokenizer.tgt_lang = tgt_lang
        inputs = self.tokenizer(text, return_tensors="pt")
        # Generate
        outputs = self.model.generate(**inputs, max_length=128)
        translated = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return translated

    def translate_chemical_to_conceptual(self, chemical_text: str) -> str:
        """Bridge To: Chemical -> Conceptual"""
        return self.translate(chemical_text, src_lang="eng_Latn", tgt_lang="eng_Latn")

    def translate_conceptual_to_chemical(self, conceptual_text: str) -> str:
        """Bridge From: Conceptual -> Chemical"""
        return self.translate(conceptual_text, src_lang="eng_Latn", tgt_lang="eng_Latn")

if __name__ == "__main__":
    print("=== HF Translator (Real) ===")
    print("Note: This requires HF + torch. If not installed, it will raise ImportError.")
    try:
        translator = HFTranslator(base_model="facebook/nllb-200-distilled-600M", adapter_path=None)
        result = translator.translate("Ca2+ 70, Dopamine 60, Glutamate 80")
        print(f"  Chemical -> Conceptual: {result}")
    except ImportError as e:
        print(f"  HF not installed: {e}")
        print("  Use translation_engine.py (mock) for game logic without HF.")
    except Exception as e:
        print(f"  HF error (model download may need internet): {e}")
        print("  Use translation_engine.py (mock) for offline game.")