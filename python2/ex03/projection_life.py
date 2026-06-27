import matplotlib.pyplot as plt
from load_csv import load


def display_projection(year: str) -> None:
    """Display scatter plot of life expectancy vs
    GDP per capita for a given year"""
    gdp = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    life = load("life_expectancy_years.csv")
    if gdp is None or life is None:
        return
    if year not in gdp.columns or year not in life.columns:
        print(f"Error: Year {year} not found in dataset")
        return
    gdp_year = gdp.set_index("country")[year].dropna()
    life_year = life.set_index("country")[year].dropna()
    common = gdp_year.index.intersection(life_year.index)
    gdp_values = gdp_year[common].astype(float)
    life_values = life_year[common].astype(float)
    plt.scatter(gdp_values, life_values)
    plt.title(year)
    plt.xlabel("Gross domestic product")
    plt.ylabel("Life Expectancy")
    plt.xscale("log")
    plt.show()


def main():
    """display life expectancy vs GDP scatter for year 1900"""
    try:
        display_projection("1900")
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
