from os import path

import pandas as pd


def question_1(df):
    texas_data = df[df["State"] == "Texas"]
    florida_data = df[df["State"] == "Florida"]

    texas_female_total = texas_data["Female"].sum()
    florida_female_total = florida_data["Female"].sum()

    print("Question 1: Which state has more female recipients?")
    print(
        f"Texas female total = {texas_female_total:,.0f} "
        f"({texas_female_total / 131_000 * 100:.2f}%)"
    )
    print(
        f"Florida female total = {florida_female_total:,.0f} "
        f"({florida_female_total / 172_000 * 100:.2f}%)"
    )

    if texas_female_total > florida_female_total:
        print("Answer: Texas")
    elif florida_female_total > texas_female_total:
        print("Answer: Florida")
    else:
        print("Answer: Texas and Florida are tied")

    return texas_female_total, florida_female_total


def question_2(df):
    texas_data = df[df["State"] == "Texas"]
    florida_data = df[df["State"] == "Florida"]

    texas_male_total = texas_data["Male"].sum()
    florida_male_total = florida_data["Male"].sum()

    print("\nQuestion 2: Which state has more male recipients?")
    print(
        f"Texas male total = {texas_male_total:,.0f} "
        f"({texas_male_total / 1_403_000 * 100:.2f}%)"
    )
    print(
        f"Florida male total = {florida_male_total:,.0f} "
        f"({florida_male_total / 1_207_000 * 100:.2f}%)"
    )

    if texas_male_total > florida_male_total:
        print("Answer: Texas")
    elif florida_male_total > texas_male_total:
        print("Answer: Florida")
    else:
        print("Answer: Texas and Florida are tied")

    return texas_male_total, florida_male_total


def question_3(df):
    age_45_64_total = df["Age: 45-64"].sum()
    age_65_plus_total = df["Age: 65 or older"].sum()

    print("\nQuestion 3: Which age group has more recipients?")
    print("Age 45-64 total =", age_45_64_total)
    print("Age 65 or older total =", age_65_plus_total)

    if age_45_64_total > age_65_plus_total:
        print("Answer: Age 45-64")
    elif age_65_plus_total > age_45_64_total:
        print("Answer: Age 65 or older")
    else:
        print("Answer: The age groups are tied")

    return age_45_64_total, age_65_plus_total


def main(full_path_to_file):
    if not path.exists(full_path_to_file):
        print("File does not exist", full_path_to_file)
        return None

    df = pd.read_csv(full_path_to_file, thousands=",")

    female_totals = question_1(df)
    male_totals = question_2(df)
    age_totals = question_3(df)

    return female_totals, male_totals, age_totals


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    filename = "export.csv"
    path_to_data_folder = "Phase 2- Execute Code/"
    full_path_to_file = path_to_data_folder + filename
    results = main(full_path_to_file)

    if results is not None:
        female_totals, male_totals, age_totals = results

        plt.title("Female Disability Compensation Recipients")
        plt.bar(["Texas (TX)", "Florida (FL)"], female_totals)
        plt.ylabel("Female recipients")
        plt.show()

        plt.title("Male Disability Compensation Recipients")
        plt.bar(["Texas (TX)", "Florida (FL)"], male_totals)
        plt.ylabel("Male recipients")
        plt.show()

        plt.title("Disability Compensation Recipients by Age Group")
        plt.bar(["Age 45-64", "Age 65 or older"], age_totals)
        plt.ylabel("Recipients")
        plt.show()
