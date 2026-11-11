from os.path import exists

import pandas as pd


def question_1(df):
    texas_data = df[df["State"] == "Texas"]
    florida_data = df[df["State"] == "Florida"]

    texas_female_total = 0
    for value in texas_data["Female"]:
        if value > 0:
            texas_female_total += int(value)

    florida_female_total = 0
    for value in florida_data["Female"]:
        if value > 0:
            florida_female_total += int(value)

    print("Question 1: Which state has more female recipients?")
    print("Texas female total =", texas_female_total)
    print("Florida female total =", florida_female_total)

    if texas_female_total > florida_female_total:
        print("Answer: Texas")
    elif florida_female_total > texas_female_total:
        print("Answer: Florida")
    else:
        print("Answer: Texas and Florida are tied")


def question_2(df):
    texas_data = df[df["State"] == "Texas"]
    florida_data = df[df["State"] == "Florida"]

    texas_male_total = 0
    for value in texas_data["Male"]:
        if value > 0:
            texas_male_total += int(value)

    florida_male_total = 0
    for value in florida_data["Male"]:
        if value > 0:
            florida_male_total += int(value)

    print("\nQuestion 2: Which state has more male recipients?")
    print("Texas male total =", texas_male_total)
    print("Florida male total =", florida_male_total)

    if texas_male_total > florida_male_total:
        print("Answer: Texas")
    elif florida_male_total > texas_male_total:
        print("Answer: Florida")
    else:
        print("Answer: Texas and Florida are tied")


def question_3(df):
    age_45_64_total = 0
    for value in df["Age: 45-64"]:
        if value > 0:
            age_45_64_total += int(value)

    age_65_plus_total = 0
    for value in df["Age: 65 or older"]:
        if value > 0:
            age_65_plus_total += int(value)

    print("\nQuestion 3: Which age group has more recipients?")
    print("Age 45-64 total =", age_45_64_total)
    print("Age 65 or older total =", age_65_plus_total)

    if age_45_64_total > age_65_plus_total:
        print("Answer: Age 45-64")
    elif age_65_plus_total > age_45_64_total:
        print("Answer: Age 65 or older")
    else:
        print("Answer: The age groups are tied")


if __name__ == "__main__":
    data_file = "Phase 2- Execute Code\\export.csv"

    if not exists(data_file):
        raise FileNotFoundError("Could not find export.csv in the same folder as this script.")

    df = pd.read_csv(data_file, thousands=",")

    question_1(df)
    question_2(df)
    question_3(df)
