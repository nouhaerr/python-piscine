import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Generate a random 15-character lowercase ID"""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """A dataclass representing a student with auto-generated login and ID"""
    name: str
    surname: str
    active: bool = True
    login: str = field(
        default_factory=str,  # placeholder, on le remplace dans __post_init__
        init=False
    )

    # id est généré aléatoirement
    # init=False => Student(id="toto") lèvera TypeError
    id: str = field(default_factory=generate_id, init=False)

    def __post_init__(self):
        """Called automatically by dataclass after __init__ runs
        Used to compute fields that depend on other fields (like login).
        """
        self.login = (self.name[0] + self.surname).capitalize()


def main():
    """Test the Student dataclass"""
    student = Student(name="Edward", surname="agle")
    print(student)
    # Tester que id ne peut pas être initialisé
    try:
        bad = Student(name="Edward", surname="agle", id="toto")
        print(bad)
    except TypeError as e:
        print(f"...\nTypeError: {e}")


if __name__ == "__main__":
    main()
