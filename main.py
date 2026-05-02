from src.load_data import SUBJECTS
from src.evaluate import run_all
from src.statistics import full_statistical_report
from src.visualize import plot_grouped_bar, plot_heatmap, plot_confidence_intervals
import pandas as pd

if __name__ == "__main__":
    print("🔬 Deney başlıyor...")
    
    # 1. Deneyi çalıştır (veya var olan sonuçları yükle)
    try:
        results = pd.read_csv("results/all_results.csv")
        print("✅ Mevcut sonuçlar yüklendi.")
    except FileNotFoundError:
        results = run_all(SUBJECTS, n_samples=50)
    
    # 2. İstatistiksel analiz
    full_statistical_report(results)
    
    # 3. Grafikler
    plot_grouped_bar(results)
    plot_heatmap(results)
    plot_confidence_intervals(results)
    
    print("\n✅ Tüm işlemler tamamlandı!")