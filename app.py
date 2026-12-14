def greet(name: str) -> str:
    """Return a personalized greeting for the given user name."""
    if not name.strip():
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"
