from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family"""
    def __init__(self, first_name, is_alive=True):
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def die(self):
        """Kill the Baratheon character"""
        self.is_alive = False

    def __str__(self) -> str:
        """Return a readable string representation of the Baratheon"""
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"

    def __repr__(self) -> str:
        """Return a technical string representation of the Baratheon"""
        return self.__str__()


class Lannister(Character):
    """Representing the Lannister family"""
    def __init__(self, first_name, is_alive=True):
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def die(self):
        """Kill the Lannister character"""
        self.is_alive = False

    def __str__(self) -> str:
        """Return a readable string representation of the Lannister"""
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"

    def __repr__(self) -> str:
        """Return a technical string representation of the Lannister"""
        return self.__str__()

    @classmethod
    def create_lannister(cls, first_name: str, is_alive: bool = True):
        """Create and return a new Lannister character"""
        return cls(first_name, is_alive)


def main():
    """Test the Baratheon and Lannister classes"""
    Robert = Baratheon("Robert")
    print(Robert.__dict__)
    print(Robert.__str__)    # Shows the bound method object (not calling it)
    print(Robert.__repr__)   # Same
    print(Robert.is_alive)
    Robert.die()
    print(Robert.is_alive)
    print(Robert.__doc__)
    print("---")
    Cersei = Lannister("Cersei")
    print(Cersei.__dict__)
    print(Cersei.__str__)
    print(Cersei.is_alive)
    print("---")
    Jaine = Lannister.create_lannister("Jaine", True)
    print(f"Name : {Jaine.first_name, type(Jaine).__name__},\
        Alive : {Jaine.is_alive}")


if __name__ == "__main__":
    main()
