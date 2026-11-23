from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base for any character, alive or dead."""

    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        """Store the character's first name and health state."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Set the character's health state to dead."""
        self.is_alive = False


class Stark(Character):
    """A member of House Stark."""

    def __init__(self, first_name, is_alive=True):
        """Create a Stark by delegating setup to Character."""
        super().__init__(first_name, is_alive)


def main():
    """Quick self-test: create a Stark and kill it."""
    ned = Stark("Ned")
    print(ned.__dict__)
    ned.die()
    print(ned.__dict__)


if __name__ == "__main__":
    main()
