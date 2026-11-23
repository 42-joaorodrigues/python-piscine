from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name, is_alive=True):
        """Create a Baratheon with the family's traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def __str__(self):
        """Return a readable description of the character."""
        return self.__repr__()

    def __repr__(self):
        """Return the family traits as a string."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name, is_alive=True):
        """Create a Lannister with the family's traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def __str__(self):
        """Return a readable description of the character."""
        return self.__repr__()

    def __repr__(self):
        """Return the family traits as a string."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    @classmethod
    def create_lannister(cls, first_name, is_alive=True):
        """Create and return a new Lannister."""
        return cls(first_name, is_alive)


def main():
    """Quick self-test: create one of each family."""
    print(repr(Baratheon("Robert")))
    print(Lannister.create_lannister("Jaime"))


if __name__ == "__main__":
    main()
