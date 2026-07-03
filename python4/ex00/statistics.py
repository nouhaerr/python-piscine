from typing import Any


def mean(data: tuple) -> float:
    """"Calculate the mean of a dataset"""
    return sum(data) / len(data)


def median(data: tuple) -> float:
    """Calculate the median of a dataset"""
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2

    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    else:
        return sorted_data[mid]


def quartile(data: tuple) -> float:
    """Calculate the 25% and 75% quartiles of a dataset"""
    sorted_data = sorted(data)
    n = len(sorted_data)

    # Q1 = médiane de la première moitié
    # Q3 = médiane de la deuxième moitié
    q1 = float(sorted_data[n // 4])
    q3 = float(sorted_data[(3 * n) // 4])
    return [q1, q3]


def std(data: tuple) -> float:
    """Calculate the standard deviation of a dataset"""
    m = mean(data)
    variance_val = sum((x - m) ** 2 for x in data) / len(data)
    return variance_val ** 0.5


def variance(data: tuple) -> float:
    """Calculate the variance of a dataset"""
    m = mean(data)
    return sum((x - m) ** 2 for x in data) / len(data)


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Calculate the mean, median, quartiles, standard deviation,
    and variance of a dataset"""
    OPERATIONS = {
        "mean": mean,
        "median": median,
        "quartile": quartile,
        "std": std,
        "var": variance,
    }
    for stat_name in kwargs.values():
        # Si aucune donnée ou si le nom de stat est inconnu = ERROR
        if len(args) == 0:
            print("ERROR")
            continue
        if stat_name not in OPERATIONS:
            continue

        # On récupère la fonction correspondante et on l'appelle
        result = OPERATIONS[stat_name](args)
        print(f"{stat_name} : {result}")


def main():
    """Test ft_statistics with various inputs."""
    ft_statistics(1, 42, 360, 11, 64, toto="mean",
                  tutu="median", tata="quartile")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, hello="std", world="var")
    print("-----")
    # kwargs inconnus = ERROR pour chacun
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575,
                  ejfhhe="heheh", ejdjdejn="kdekem")
    print("-----")
    # pas de données = ERROR pour chacun
    ft_statistics(toto="mean", tutu="median", tata="quartile")


if __name__ == "__main__":
    main()
