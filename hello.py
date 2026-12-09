def greet(name: str = "world") -> str:
    return f"Hello, {name}!"


def farewell(name: str = "world") -> str:
    return f"Goodbye, {name}!"


if __name__ == "__main__":
    print(greet())
    print(farewell())
