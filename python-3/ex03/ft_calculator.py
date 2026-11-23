class calculator:
    """Vector calculator: applies scalar operations to every element."""

    def __init__(self, vector):
        """Store the given vector (a list of numbers)."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add a scalar to every element and print the result."""
        self.vector = [x + object for x in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply every element by a scalar and print the result."""
        self.vector = [x * object for x in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract a scalar from every element and print the result."""
        self.vector = [x - object for x in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide every element by a scalar and print the result."""
        if object == 0:
            print("Error: division by zero")
            return
        self.vector = [x / object for x in self.vector]
        print(self.vector)


def main():
    """Quick self-test: build a calculator and show its vector."""
    v = calculator([10.0, 15.0, 20.0])
    v + 5
    v * 2
    v - 5
    v / 5
    v / 0


if __name__ == "__main__":
    main()
