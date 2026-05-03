import os
import pandas as pd
from src.load_data import SUBJECTS
from src.evaluate import run_all
from src.statistics import full_statistical_report
from src.visualize import plot_grouped_bar, plot_heatmap, plot_confidence_intervals

if __name__ == "__main__":
    print("🔬 Deney başlıyor...")

    os.makedirs("results", exist_ok=True)

    if os.path.exists("results/all_results.csv"):
        results = pd.read_csv("results/all_results.csv")
        print(" Mevcut sonuçlar yüklendi.")
    else:
        print("📊 Deney çalıştırılıyor...")
        results = run_all(SUBJECTS, n_samples=25)

    full_statistical_report(results)
    plot_grouped_bar(results)
    plot_heatmap(results)
    plot_confidence_intervals(results)

    print("\n Tüm işlemler tamamlandı!")