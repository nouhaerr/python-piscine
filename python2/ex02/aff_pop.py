import matplotlib.pyplot as plt
from load_csv import load


def parse_population(value) -> float:
    """Convert population string like '1,5M' to a float number"""
    value = str(value).strip()
    if value.endswith("M"):
        return float(value[:-1]) * 1_000_000
    elif value.endswith("k"):
        return float(value[:-1]) * 1_000
    elif value.endswith("B"):
        return float(value[:-1]) * 1_000_000_000
    return float(value)


def display_population(country1: str, country2: str) -> None:
    """Display population comparison between 2 countries"""
    df = load("population_total.csv")
    if df is None:
        return
    years = [col for col in df.columns[1:] if 1800 <= int(col) <= 2050]
    row1 = df[df["country"] == country1]
    row2 = df[df["country"] == country2]
    if row1.empty or row2.empty:
        print("Error: country not found")
        return
    values1 = [parse_population(v) for v in row1.iloc[0][years]]
    values2 = [parse_population(v) for v in row2.iloc[0][years]]
    years_int = [int(y) for y in years]

    def fmt(x, _):
        """Format y axis labels in millions"""
        if x >= 1_000_000:
            return f"{x/1_000_000:.0f}M"
        return str(int(x))

    plt.plot(years_int, values1, label=country1)
    plt.plot(years_int, values2, label=country2)
    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(fmt))
    plt.legend()
    plt.show()


def main():
    """Compare Morocco vs France population"""
    try:
        display_population("Morocco", "France")
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
