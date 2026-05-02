import pandas as pd
import numpy as np
from statsmodels.stats.contingency_tables import mcnemar
from itertools import combinations

def mcnemar_test(results_df, lang, strat1, strat2):
    """İki strateji arasında McNemar testi uygular."""
    df = results_df[results_df["language"] == lang]
    
    s1 = df[df["strategy"] == strat1].set_index(["subject"])["is_correct"]
    s2 = df[df["strategy"] == strat2].set_index(["subject"])["is_correct"]
    
    # Contingency table: [doğru/yanlış kombinasyonları]
    b = ((s1 == True) & (s2 == False)).sum()   # s1 doğru, s2 yanlış
    c = ((s1 == False) & (s2 == True)).sum()    # s1 yanlış, s2 doğru
    
    table = [[0, b], [c, 0]]
    result = mcnemar(table, exact=True)
    return {"strategy_1": strat1, "strategy_2": strat2,
            "language": lang, "p_value": result.pvalue}

def bootstrap_ci(is_correct_series, n_boot=1000, ci=0.95):
    """Bootstrap ile güven aralığı hesaplar."""
    data = is_correct_series.values
    boot_means = [
        np.mean(np.random.choice(data, size=len(data), replace=True))
        for _ in range(n_boot)
    ]
    alpha = (1 - ci) / 2
    lower = np.percentile(boot_means, alpha * 100)
    upper = np.percentile(boot_means, (1 - alpha) * 100)
    return np.mean(data), lower, upper

def full_statistical_report(results_df):
    """Tüm analizleri çalıştırıp raporlar."""
    strategies = ["zero_shot", "few_shot", "cot"]
    
    print("\n=== McNemar Testleri ===")
    for lang in ["en", "tr"]:
        for s1, s2 in combinations(strategies, 2):
            res = mcnemar_test(results_df, lang, s1, s2)
            sig = "✅ Anlamlı" if res["p_value"] < 0.05 else "❌ Anlamsız"
            print(f"[{lang.upper()}] {s1} vs {s2}: p={res['p_value']:.4f} {sig}")
    
    print("\n=== Bootstrap Güven Aralıkları (%95) ===")
    for lang in ["en", "tr"]:
        for strat in strategies:
            subset = results_df[
                (results_df["language"] == lang) &
                (results_df["strategy"] == strat)
            ]["is_correct"]
            mean, lo, hi = bootstrap_ci(subset)
            print(f"[{lang.upper()}] {strat}: {mean:.3f} [{lo:.3f}, {hi:.3f}]")