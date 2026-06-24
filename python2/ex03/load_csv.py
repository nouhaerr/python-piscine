import pandas as pd


def load(path: str) -> pd.DataFrame:
    """Load a csv file and print its dim. Returns the DataFrame or None"""
    try:
        assert isinstance(path, str), "Path must be a string"
        assert path.endswith(".csv"), "File must be a CSV"
        df = pd.read_csv(path)
        print(f"Loading dataset of dimensions {df.shape}")
        return df
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except FileNotFoundError:
        print(f"Error: File '{path}' not found")
    except Exception as e:
        print(f"Error: {e}")
    return None


def main():
    """Test load function with life expectancy dataset"""
    df = load("life_expectancy_years.csv")
    print(df)


if __name__ == "__main__":
    main()
