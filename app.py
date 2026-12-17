def greet(name):
    """Return a greeting, treating missing or whitespace-only names as guests."""
    if not name or not name.strip():
        return "Hello, Guest!"
    return f"Hello, {name.strip()}!"


if __name__ == "__main__":
    name = input("Enter your name: ")
    print(greet(name))
