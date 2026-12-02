"""Job de démo : taux de remplissage d'une station."""


def fill_rate(bikes: int, docks: int) -> float:
    capacity = bikes + docks
    if capacity == 0:
        return 0.0
    return round(bikes / capacity, 2)


def main() -> None:
    print(f"Taux de remplissage : {fill_rate(7, 13)}")


if __name__ == "__main__":
    main()
