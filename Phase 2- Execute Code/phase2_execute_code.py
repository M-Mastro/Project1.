from os import path

import pandas as pd
from scipy import stats


def _normalize_state_name(state):
    return state.strip().casefold()


def load_veteran_populations(full_path_to_file):
    population_data = pd.read_csv(full_path_to_file, skiprows=5, thousands=",")
    population_data = population_data[["State", "Grand Total"]].dropna()
    population_data["State"] = population_data["State"].str.strip()
    population_data["Grand Total"] = pd.to_numeric(
        population_data["Grand Total"], errors="coerce"
    )
    population_data = population_data.dropna(subset=["Grand Total"])
    population_data = population_data[
        ~population_data["State"].isin(
            {"State", "Grand Total", "Island Areas & Foreign"}
        )
    ]

    populations = {
        _normalize_state_name(state): (state, float(population))
        for state, population in zip(
            population_data["State"], population_data["Grand Total"]
        )
    }

    if not populations:
        raise ValueError(f"No state population data found in {full_path_to_file}")
    return populations


def disability_percentages(df, population_path, sex):
    populations = load_veteran_populations(population_path)
    recipients = {
        _normalize_state_name(state): total
        for state, total in df.groupby("State")[sex].sum().items()
    }

    unmatched_states = sorted(set(populations) - set(recipients))
    if unmatched_states:
        raise ValueError(
            f"{sex} recipient data is missing for: " + ", ".join(unmatched_states)
        )

    percentages = [
        (state, recipients[state_key] / population * 100)
        for state_key, (state, population) in populations.items()
    ]
    return sorted(percentages, key=lambda item: item[1])


def question_1(df):
    texas_data = df[df["State"] == "Texas"]
    florida_data = df[df["State"] == "Florida"]

    texas_female_total = texas_data["Female"].sum()
    florida_female_total = florida_data["Female"].sum()
    texas_male_total = texas_data["Male"].sum()
    florida_male_total = florida_data["Male"].sum()

    print("Question 1: Texas or Florida—who has more recorded recipients?")
    print(f"Texas female total = {texas_female_total:,.0f}")
    print(f"Florida female total = {florida_female_total:,.0f}")
    if texas_female_total > florida_female_total:
        print("Female recipients: Texas")
    elif florida_female_total > texas_female_total:
        print("Female recipients: Florida")
    else:
        print("Female recipients: Texas and Florida are tied")

    female_test = stats.ttest_ind(
        texas_data["Female"].dropna(),
        florida_data["Female"].dropna(),
        equal_var=False,
    )
    print(
        "Female county-level Welch t-test: "
        f"t = {female_test.statistic:.3f}, p = {female_test.pvalue:.6g}"
    )
    if female_test.statistic < 0:
        print("Florida's mean female count is higher than Texas's.")
    elif female_test.statistic > 0:
        print("Texas's mean female count is higher than Florida's.")
    else:
        print("Texas and Florida have equal mean female counts.")

    if female_test.pvalue < 0.05:
        print("The difference is statistically significant (p < 0.05).")
    else:
        print("The difference is not statistically significant (p >= 0.05).")

    print(f"Texas male total = {texas_male_total:,.0f}")
    print(f"Florida male total = {florida_male_total:,.0f}")
    if texas_male_total > florida_male_total:
        print("Male recipients: Texas")
    elif florida_male_total > texas_male_total:
        print("Male recipients: Florida")
    else:
        print("Male recipients: Texas and Florida are tied")

    male_test = stats.ttest_ind(
        texas_data["Male"].dropna(),
        florida_data["Male"].dropna(),
        equal_var=False,
    )
    print(
        "Male county-level Welch t-test: "
        f"t = {male_test.statistic:.3f}, p = {male_test.pvalue:.6g}"
    )
    if male_test.statistic < 0:
        print("Florida's mean male count is higher than Texas's.")
    elif male_test.statistic > 0:
        print("Texas's mean male count is higher than Florida's.")
    else:
        print("Texas and Florida have equal mean male counts.")

    if male_test.pvalue < 0.05:
        print("The difference is statistically significant (p < 0.05).")
    else:
        print("The difference is not statistically significant (p >= 0.05).")

    return (
        texas_female_total,
        florida_female_total,
        texas_male_total,
        florida_male_total,
    )


def question_2(female_percentages, male_percentages):
    female_rates = dict(female_percentages)
    male_rates = dict(male_percentages)
    if set(female_rates) != set(male_rates):
        raise ValueError("Female and male population files contain different states")

    states_not_higher = sorted(
        state
        for state in female_rates
        if _normalize_state_name(state)
        not in {"district of columbia", "puerto rico"}
        and female_rates[state] <= male_rates[state]
    )
    print(
        "\nQuestion 2: Are female disability percentages higher than male "
        "percentages in all U.S. states?"
    )
    print(
        "H0: The mean female percentage minus the mean male percentage "
        "is less than or equal to 0."
    )
    print(
        "Ha: The mean female percentage minus the mean male percentage "
        "is greater than 0."
    )
    test_states = [
        state
        for state in female_rates
        if _normalize_state_name(state)
        not in {"district of columbia", "puerto rico"}
    ]
    percentage_test = stats.ttest_rel(
        [female_rates[state] for state in test_states],
        [male_rates[state] for state in test_states],
        alternative="greater",
    )
    print(
        "Paired state-level t-test: "
        f"t = {percentage_test.statistic:.3f}, "
        f"p = {percentage_test.pvalue:.6g}"
    )
    if percentage_test.pvalue < 0.05:
        print("Reject H0: Female percentages are higher on average.")
    else:
        print("Fail to reject H0: There is not enough evidence that female percentages are higher on average.")
    if states_not_higher:
        print(
            "All-state result: Female percentages are not higher in every state: "
            + ", ".join(states_not_higher)
        )
    else:
        print("All-state result: Female percentages are higher in every state.")
    return states_not_higher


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

    paired_age_data = df[
        ["Age: 45-64", "Age: 65 or older"]
    ].dropna()
    age_test = stats.ttest_rel(
        paired_age_data["Age: 45-64"],
        paired_age_data["Age: 65 or older"],
    )
    print(
        "Paired county-level t-test: "
        f"t = {age_test.statistic:.3f}, p = {age_test.pvalue:.6g}"
    )
    if age_test.statistic < 0:
        print("Ages 45-64 mean is lower than the 65+ mean.")
    elif age_test.statistic > 0:
        print("Ages 45-64 mean is higher than the 65+ mean.")
    else:
        print("Ages 45-64 and 65+ means are equal.")

    if age_test.pvalue < 0.05:
        print("The difference is statistically significant (p < 0.05).")
    else:
        print("The difference is not statistically significant (p >= 0.05).")

    return age_45_64_total, age_65_plus_total


def main(
    full_path_to_file,
    female_population_path=None,
    male_population_path=None,
):
    data_folder = path.dirname(path.abspath(full_path_to_file))
    if female_population_path is None:
        female_population_path = path.join(data_folder, "female statepopulations.csv")
    if male_population_path is None:
        male_population_path = path.join(data_folder, "male statepopulations.csv")

    if not path.exists(full_path_to_file):
        print("File does not exist", full_path_to_file)
        return None
    for population_path in (female_population_path, male_population_path):
        if not path.exists(population_path):
            print("File does not exist", population_path)
            return None

    df = pd.read_csv(full_path_to_file, thousands=",")

    recipient_totals = question_1(df)
    state_female_percentages = disability_percentages(
        df, female_population_path, "Female"
    )
    state_male_percentages = disability_percentages(
        df, male_population_path, "Male"
    )
    question_2(state_female_percentages, state_male_percentages)
    age_totals = question_3(df)

    return (
        recipient_totals,
        age_totals,
        state_female_percentages,
        state_male_percentages,
    )


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    filename = "export.csv"
    path_to_data_folder = path.dirname(path.abspath(__file__))
    full_path_to_file = path.join(path_to_data_folder, filename)
    female_population_path = path.join(
        path_to_data_folder, "female statepopulations.csv"
    )
    male_population_path = path.join(
        path_to_data_folder, "male statepopulations.csv"
    )
    results = main(full_path_to_file, female_population_path, male_population_path)

    if results is not None:
        (
            recipient_totals,
            age_totals,
            state_female_percentages,
            state_male_percentages,
        ) = results

        texas_female, florida_female, texas_male, florida_male = recipient_totals
        plt.title("Female Disability Compensation Recipients: Texas vs. Florida")
        plt.bar(["Texas (TX)", "Florida (FL)"], [texas_female, florida_female])
        plt.ylabel("Female recipients")
        plt.show()

        plt.title("Male Disability Compensation Recipients: Texas vs. Florida")
        plt.bar(["Texas (TX)", "Florida (FL)"], [texas_male, florida_male])
        plt.ylabel("Male recipients")
        plt.show()

        female_rates = dict(state_female_percentages)
        male_rates = dict(state_male_percentages)

        states = sorted(female_rates, key=female_rates.get)
        female_percentages = [female_rates[state] for state in states]
        male_percentages = [male_rates[state] for state in states]
        y_positions = list(range(len(states)))
        bar_height = 0.4
        figure, axis = plt.subplots(figsize=(12, 15))
        female_bars = axis.barh(
            [position - bar_height / 2 for position in y_positions],
            female_percentages,
            height=bar_height,
            label="Female",
        )
        male_bars = axis.barh(
            [position + bar_height / 2 for position in y_positions],
            male_percentages,
            height=bar_height,
            label="Male",
        )
        axis.bar_label(female_bars, fmt="%.1f%%", padding=3, fontsize=7)
        axis.bar_label(male_bars, fmt="%.1f%%", padding=3, fontsize=7)
        axis.set_title(
            "Female and Male Veterans Receiving Disability Compensation by State"
        )
        axis.set_xlabel(
            "Disability recipients as a percentage of same-sex veteran population"
        )
        axis.set_yticks(y_positions)
        axis.set_yticklabels(states)
        axis.set_xlim(0, max(max(female_percentages), max(male_percentages)) + 8)
        axis.legend()
        axis.grid(axis="x", alpha=0.25)
        figure.tight_layout()
        plt.show()

        plt.title("Disability Compensation Recipients by Age Group")
        plt.bar(["Age 45-64", "Age 65 or older"], age_totals)
        plt.ylabel("Recipients")
        plt.show()
