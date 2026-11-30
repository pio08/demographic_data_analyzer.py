import pandas as pd


def calculate_demographic_data(print_data=True):
    # Lê os dados do arquivo
    df = pd.read_csv("adult.data.csv")

    # Quantas pessoas de cada raça? (série com a raça como índice)
    race_count = df["race"].value_counts()

    # Idade média dos homens
    average_age_men = round(df[df["sex"] == "Male"]["age"].mean(), 1)

    # Porcentagem com diploma de bacharel
    percentage_bachelors = round((df["education"] == "Bachelors").mean() * 100, 1)

    # Ensino superior (Bachelors, Masters, Doctorate) x sem ensino superior
    higher = df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    higher_education = df[higher]
    lower_education = df[~higher]

    # Porcentagem com ensino superior que ganha >50K
    higher_education_rich = round((higher_education["salary"] == ">50K").mean() * 100, 1)
    # Porcentagem sem ensino superior que ganha >50K
    lower_education_rich = round((lower_education["salary"] == ">50K").mean() * 100, 1)

    # Mínimo de horas trabalhadas por semana
    min_work_hours = df["hours-per-week"].min()

    # Dentre quem trabalha o mínimo de horas, % que ganha >50K
    num_min_workers = df[df["hours-per-week"] == min_work_hours]
    rich_percentage = round((num_min_workers["salary"] == ">50K").mean() * 100, 1)

    # País com maior porcentagem de pessoas que ganham >50K
    country_earn = df[df["salary"] == ">50K"]["native-country"].value_counts()
    country_total = df["native-country"].value_counts()
    country_pct = (country_earn / country_total) * 100
    highest_earning_country = country_pct.idxmax()
    highest_earning_country_percentage = round(country_pct.max(), 1)

    # Profissão mais popular entre quem ganha >50K na Índia
    top_IN_occupation = df[
        (df["native-country"] == "India") & (df["salary"] == ">50K")
    ]["occupation"].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
