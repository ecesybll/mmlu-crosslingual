import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from src.statistics import bootstrap_ci

# Renk paleti
COLORS = {"zero_shot": "#4C72B0", "few_shot": "#DD8452", "cot": "#55A868"}
STRATEGY_LABELS = {"zero_shot": "Zero-Shot", "few_shot": "Few-Shot", "cot": "CoT"}

def plot_grouped_bar(results_df, save_path="results/fig1_grouped_bar.png"):
    """Figure 1: Grouped bar chart - strateji × kategori × dil"""
    category_map = {
        "high_school_mathematics": "STEM",
        "high_school_physics": "STEM",
        "abstract_algebra": "STEM",
        "philosophy": "Humanities",
        "world_history": "Humanities",
        "sociology": "Social Sciences",
        "psychology": "Social Sciences",
    }
    results_df["category"] = results_df["subject"].map(category_map)
    
    grouped = results_df.groupby(["language", "category", "strategy"])["is_correct"].mean().reset_index()
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)
    
    for ax, lang, title in zip(axes, ["en", "tr"], ["English", "Turkish"]):
        data = grouped[grouped["language"] == lang]
        categories = data["category"].unique()
        x = np.arange(len(categories))
        width = 0.25
        
        for i, strat in enumerate(["zero_shot", "few_shot", "cot"]):
            vals = [data[(data["category"] == c) & (data["strategy"] == strat)]["is_correct"].values[0]
                    for c in categories]
            ax.bar(x + i * width, vals, width, label=STRATEGY_LABELS[strat],
                   color=COLORS[strat])
        
        ax.set_title(title, fontsize=14, fontweight="bold")
        ax.set_xticks(x + width)
        ax.set_xticklabels(categories, fontsize=10)
        ax.set_ylabel("Accuracy")
        ax.set_ylim(0, 1)
        ax.legend()
    
    plt.suptitle("Prompting Strategy Accuracy by Category and Language", fontsize=15)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    print(f"Kaydedildi: {save_path}")

def plot_heatmap(results_df, save_path="results/fig2_heatmap.png"):
    """Figure 2: EN-TR farkı heatmap"""
    pivot = results_df.groupby(["subject", "language", "strategy"])["is_correct"].mean().unstack("language")
    pivot["diff"] = pivot["en"] - pivot["tr"]
    
    heat_data = pivot["diff"].unstack("strategy")
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(heat_data, annot=True, fmt=".2f", cmap="RdYlGn_r",
                center=0, linewidths=0.5)
    plt.title("EN - TR Accuracy Difference per Subject & Strategy\n(Red = English better, Green = Turkish better)")
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    print(f"Kaydedildi: {save_path}")

def plot_confidence_intervals(results_df, save_path="results/fig3_ci_plot.png"):
    """Figure 3: Bootstrap CI dot-and-whisker plot"""
    strategies = ["zero_shot", "few_shot", "cot"]
    languages = ["en", "tr"]
    
    fig, ax = plt.subplots(figsize=(10, 5))
    
    y_pos = 0
    yticks, ylabels = [], []
    
    for lang in languages:
        for strat in strategies:
            subset = results_df[
                (results_df["language"] == lang) &
                (results_df["strategy"] == strat)
            ]["is_correct"]
            mean, lo, hi = bootstrap_ci(subset)
            
            ax.plot([lo, hi], [y_pos, y_pos], color=COLORS[strat], linewidth=2)
            ax.scatter(mean, y_pos, color=COLORS[strat], s=80, zorder=5)
            
            yticks.append(y_pos)
            ylabels.append(f"[{lang.upper()}] {STRATEGY_LABELS[strat]}")
            y_pos += 1
        y_pos += 0.5  # Diller arası boşluk
    
    ax.set_yticks(yticks)
    ax.set_yticklabels(ylabels)
    ax.set_xlabel("Accuracy")
    ax.set_title("95% Bootstrap Confidence Intervals by Strategy & Language")
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    print(f"Kaydedildi: {save_path}")