import matplotlib.pyplot as plt
from load_csv import load


def display_life_expectancy(country: str) -> None:
    """Display life expectancy over time for a given country."""
    df = load("life_expectancy_years.csv")
    if df is None:
        return
    row = df[df["country"] == country]
    if row.empty:
        print(f"Error: Country '{country}' not found")
        return
    years = [int(y) for y in df.columns[1:]]
    values = row.iloc[0, 1:].astype(float).tolist()
    plt.plot(years, values)
    plt.title(f"{country} Life expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")
    plt.show()


def main():
    """display life expectancy for Morocco (1337 Benguerir campus)"""
    try:
        display_life_expectancy("Morocco")
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
