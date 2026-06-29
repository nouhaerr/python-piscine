from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Represents a king who inherits from both Baratheon and Lannister
    This creates a diamond inheritance structure. Python resolves this
    using C3 linearization (MRO) to ensure each parent is called once"""
    def __init__(self, first_name: str, is_alive: bool = True):
        """Initialize the king, inheriting Baratheon traits by default"""
        super().__init__(first_name, is_alive)

    def set_eyes(self, color: str) -> None:
        """Set the eye color of the king"""
        self.eyes = color

    def get_eyes(self) -> str:
        """Return the eye color of the King."""
        return self.eyes

    def set_hairs(self, color: str) -> None:
        """Set the hair color of the King."""
        self.hairs = color

    def get_hairs(self) -> str:
        """Return the hair color of the King."""
        return self.hairs


def main():
    """Test the King class and its diamond inheritance"""
    Joffrey = King("Joffrey")
    print(Joffrey.__dict__)
    Joffrey.set_eyes("blue")
    Joffrey.set_hairs("light")
    print(Joffrey.get_eyes())
    print(Joffrey.get_hairs())
    print(Joffrey.__dict__)
    # Bonus: inspect the Method Resolution Order
    # print(King.__mro__)


if __name__ == "__main__":
    main()
