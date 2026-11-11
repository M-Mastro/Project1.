# This script answers the three questions in Phase 2.
# It follows the same simple style as the lecture examples:
# define a few helper functions, then run them in __main__.

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# ---------------------------------------------------------
# Look for the dataset
# ---------------------------------------------------------
def find_data_file():
    candidates = [
        "fy_2025_disability_compensation_recipients_by_county.csv",
        "veterans_disability_recipients.csv",
        "disability_compensation_recipients.csv",
        "data/fy_2025_disability_compensation_recipients_by_county.csv",
        "data/veterans_disability_recipients.csv",
        "data/disability_compensation_recipients.csv",
    ]

    current_folder = Path(__file__).resolve().parent

    for name in candidates:
        path = current_folder / name
        if path.exists():
            return str(path)

    data_folder = current_folder / "data"
    if data_folder.exists():
        for file in data_folder.iterdir():
            if file.suffix.lower() == ".csv":
                return str(file)

    for file in current_folder.iterdir():
        if file.suffix.lower() == ".csv":
            return str(file)

    return None


# ---------------------------------------------------------
# Clean the data and check for columns
# ---------------------------------------------------------
def clean_number(series):
    cleaned = series.astype(str).str.replace(",", "", regex=False)
    cleaned = cleaned.str.replace("$", "", regex=False)
    cleaned = cleaned.str.strip()
    return pd.to_numeric(cleaned, errors="coerce").fillna(0)


def get_column(df, names):
    for name in names:
        for col in df.columns:
            if str(col).lower() == name.lower():
                return col
            if name.lower() in str(col).lower():
                return col
    return None


# ---------------------------------------------------------
# Graph helper
# ---------------------------------------------------------
def make_bar_chart(labels, values, title, file_name):
    plt.figure(figsize=(6, 4))
    plt.bar(labels, values, color=["#4C72B0", "#55A868"])
    plt.title(title)
    plt.ylabel("Total recipients")
    plt.tight_layout()
    plt.savefig(file_name, dpi=300)
    plt.close()


# ---------------------------------------------------------
# Question 1: TX or FL female recipients
# ---------------------------------------------------------
def question_1(df):
    state_col = get_column(df, ["state", "state_name", "state name", "county state"])
    female_col = get_column(df, ["female recipients", "female_recipients", "female", "female total"])

    if state_col is None or female_col is None:
        raise ValueError("Could not find the state or female columns in the dataset.")

    df = df.copy()
    df[female_col] = clean_number(df[female_col])

    tx_total = df.loc[df[state_col].astype(str).str.contains("TX", case=False, na=False), female_col].sum()
    fl_total = df.loc[df[state_col].astype(str).str.contains("FL", case=False, na=False), female_col].sum()

    if tx_total >= fl_total:
        answer = "TX"
    else:
        answer = "FL"

    print("Question 1: TX or FL have the highest female recipients?")
    print("Texas female total = ", tx_total)
    print("Florida female total = ", fl_total)
    print("Answer = ", answer)

    make_bar_chart(["TX", "FL"], [tx_total, fl_total], "Female recipients in TX and FL", "female_results.png")


# ---------------------------------------------------------
# Question 2: TX or FL male recipients
# ---------------------------------------------------------
def question_2(df):
    state_col = get_column(df, ["state", "state_name", "state name", "county state"])
    male_col = get_column(df, ["male recipients", "male_recipients", "male", "male total"])

    if state_col is None or male_col is None:
        raise ValueError("Could not find the state or male columns in the dataset.")

    df = df.copy()
    df[male_col] = clean_number(df[male_col])

    tx_total = df.loc[df[state_col].astype(str).str.contains("TX", case=False, na=False), male_col].sum()
    fl_total = df.loc[df[state_col].astype(str).str.contains("FL", case=False, na=False), male_col].sum()

    if tx_total >= fl_total:
        answer = "TX"
    else:
        answer = "FL"

    print("\nQuestion 2: TX or FL have the highest male recipients?")
    print("Texas male total = ", tx_total)
    print("Florida male total = ", fl_total)
    print("Answer = ", answer)

    make_bar_chart(["TX", "FL"], [tx_total, fl_total], "Male recipients in TX and FL", "male_results.png")


# ---------------------------------------------------------
# Question 3: 45-64 vs 65+
# ---------------------------------------------------------
def question_3(df):
    age_45_64 = get_column(df, ["age 45-64", "45-64", "ages 45-64", "45_64"])
    age_65_plus = get_column(df, ["age 65+", "65+", "age 65 plus", "65 plus", "65_and_over"])

    if age_45_64 is None or age_65_plus is None:
        raise ValueError("Could not find the age columns in the dataset.")

    df = df.copy()
    df[age_45_64] = clean_number(df[age_45_64])
    df[age_65_plus] = clean_number(df[age_65_plus])

    total_45_64 = df[age_45_64].sum()
    total_65_plus = df[age_65_plus].sum()

    if total_45_64 >= total_65_plus:
        answer = "45-64"
    else:
        answer = "65+"

    print("\nQuestion 3: Which age group has more recipients?")
    print("45-64 total = ", total_45_64)
    print("65+ total = ", total_65_plus)
    print("Answer = ", answer)

    make_bar_chart(["45-64", "65+"], [total_45_64, total_65_plus], "Recipients by age group", "age_results.png")


# ---------------------------------------------------------
# Main program
# ---------------------------------------------------------
def main():
    data_file = find_data_file()

    if data_file is None:
        print("No CSV file found in the project folder.")
        print("Put the disability dataset in this folder or in a data folder.")
        return

    print("Using file:", data_file)
    df = pd.read_csv(data_file)
    print(df.head())

    question_1(df)
    question_2(df)
    question_3(df)


if __name__ == "__main__":
    main()
