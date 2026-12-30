"""
Learning Analytics — what actually moves student exam scores?

Dataset: "Students Performance in Exams" (public, Kaggle) — 1,000 students,
math / reading / writing scores plus background factors: gender, parental
education, lunch type, and whether the student completed a test
preparation course.

Run:  python3 analysis.py
Outputs: charts/*.png + a findings summary printed to the console.
The notebook (analysis.ipynb) tells the same story step by step.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).parent
SCORES = ["math score", "reading score", "writing score"]


def load() -> pd.DataFrame:
    df = pd.read_csv(BASE / "data" / "StudentsPerformance.csv")
    df["average score"] = df[SCORES].mean(axis=1)
    return df


def chart_prep_course(df: pd.DataFrame) -> None:
    grouped = df.groupby("test preparation course")[SCORES].mean()
    ax = grouped.plot(kind="bar", figsize=(7, 4), rot=0)
    ax.set_title("Average scores: test preparation course — completed vs none")
    ax.set_ylabel("Average score")
    ax.set_xlabel("")
    ax.legend(title="Subject")
    plt.tight_layout()
    plt.savefig(BASE / "charts" / "scores_by_prep_course.png", dpi=150)
    plt.close()


def chart_parental_education(df: pd.DataFrame) -> None:
    order = ["some high school", "high school", "some college",
             "associate's degree", "bachelor's degree", "master's degree"]
    grouped = (df.groupby("parental level of education")["average score"]
               .mean().reindex(order))
    ax = grouped.plot(kind="bar", figsize=(8, 4), rot=20, color="#4C72B0")
    ax.set_title("Average score by parental level of education")
    ax.set_ylabel("Average score (mean of 3 subjects)")
    ax.set_xlabel("")
    plt.tight_layout()
    plt.savefig(BASE / "charts" / "scores_by_parental_education.png", dpi=150)
    plt.close()


def chart_distributions(df: pd.DataFrame) -> None:
    ax = df[SCORES].plot(kind="hist", bins=20, alpha=0.55, figsize=(8, 4))
    ax.set_title("Score distributions — math, reading, writing")
    ax.set_xlabel("Score")
    plt.tight_layout()
    plt.savefig(BASE / "charts" / "score_distributions.png", dpi=150)
    plt.close()


def main() -> None:
    df = load()
    print(f"Students: {len(df)}   Columns: {len(df.columns)}")
    print(f"Missing values: {int(df.isna().sum().sum())}\n")

    print("Average score by subject:")
    print(df[SCORES].mean().round(2).to_string(), "\n")

    prep = df.groupby("test preparation course")["average score"].mean()
    print("Average score (all subjects) by test preparation:")
    print(prep.round(2).to_string())
    print(f"-> Completing a prep course is associated with "
          f"+{prep['completed'] - prep['none']:.1f} points on average.\n")

    edu = df.groupby("parental level of education")["average score"].mean()
    print("Average score by parental education (lowest -> highest):")
    print(edu.sort_values().round(2).to_string(), "\n")

    lunch = df.groupby("lunch")["average score"].mean()
    print("Average score by lunch type:")
    print(lunch.round(2).to_string(), "\n")

    print("Correlations between subjects:")
    print(df[SCORES].corr().round(2).to_string(), "\n")

    chart_prep_course(df)
    chart_parental_education(df)
    chart_distributions(df)
    print("Charts saved to charts/ — see README.md for the honest findings.")


if __name__ == "__main__":
    main()
