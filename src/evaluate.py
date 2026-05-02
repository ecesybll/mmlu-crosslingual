import pandas as pd
from tqdm import tqdm
from prompting import build_prompt, query_model, extract_answer

STRATEGIES = ["zero_shot", "few_shot", "cot"]
ANSWER_MAP = {0: "A", 1: "B", 2: "C", 3: "D"}

def run_experiment(df, strategy, language, subject):
    """Bir strateji + dil kombinasyonu için tüm soruları çalıştırır."""
    results = []
    
    for _, row in tqdm(df.iterrows(), total=len(df),
                       desc=f"{subject} | {language} | {strategy}"):
        
        prompt = build_prompt(row, strategy, language)
        response = query_model(prompt)
        predicted = extract_answer(response)
        correct_letter = ANSWER_MAP.get(row["answer"])
        
        results.append({
            "subject": subject,
            "language": language,
            "strategy": strategy,
            "predicted": predicted,
            "correct": correct_letter,
            "is_correct": predicted == correct_letter,
            "raw_response": response
        })
    
    return pd.DataFrame(results)

def run_all(subjects, n_samples=50):
    """Tüm kombinasyonları çalıştırır ve sonuçları kaydeder."""
    from load_data import load_sample
    all_results = []
    
    for subject in subjects:
        en_df, tr_df = load_sample(subject, n=n_samples)
        
        for strategy in STRATEGIES:
            # İngilizce
            r_en = run_experiment(en_df, strategy, "en", subject)
            all_results.append(r_en)
            
            # Türkçe
            r_tr = run_experiment(tr_df, strategy, "tr", subject)
            all_results.append(r_tr)
    
    final = pd.concat(all_results, ignore_index=True)
    final.to_csv("results/all_results.csv", index=False)
    print("✅ Sonuçlar kaydedildi: results/all_results.csv")
    return final