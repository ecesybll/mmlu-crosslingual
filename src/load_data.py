from datasets import load_dataset
import pandas as pd

# MMLU kategorileri
SUBJECTS = [
    "high_school_mathematics", "high_school_physics",
    "high_school_chemistry", "abstract_algebra",        # STEM
    "philosophy", "world_history", "high_school_history", # Humanities
    "sociology", "psychology", "political_science"        # Social Sciences
]

def load_english_mmlu(subject, split="test"):
    """İngilizce MMLU verisini yükler."""
    dataset = load_dataset("cais/mmlu", subject, split=split)
    return pd.DataFrame(dataset)

def load_turkish_mmlu(subject, split="test"):
    """Türkçe MMLU verisini yükler."""
    dataset = load_dataset("malhajar/mmlu_tr-v0.2", subject, split=split)
    return pd.DataFrame(dataset)

def load_sample(subject, n=50):
    """Her iki dilden n örnek alır."""
    en = load_english_mmlu(subject).head(n)
    tr = load_turkish_mmlu(subject).head(n)
    return en, tr

if __name__ == "__main__":
    en, tr = load_sample("high_school_mathematics", n=10)
    print("İngilizce örnek:\n", en.head(2))
    print("Türkçe örnek:\n", tr.head(2))