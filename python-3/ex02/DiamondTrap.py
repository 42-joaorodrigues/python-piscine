from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """A false king: a Baratheon by name, a Lannister by blood."""

    def set_eyes(self, color):
        """Change the king's eye color."""
        self.eyes = color

    def get_eyes(self):
        """Return the king's eye color."""
        return self.eyes

    def set_hairs(self, color):
        """Change the king's hair color."""
        self.hairs = color

    def get_hairs(self):
        """Return the king's hair color."""
        return self.hairs


def main():
    """Quick self-test: crown a king and change his looks."""
    king = King("Joffrey")
    king.set_eyes("blue")
    king.set_hairs("light")
    print(king.get_eyes(), king.get_hairs(), king)


if __name__ == "__main__":
    main()
