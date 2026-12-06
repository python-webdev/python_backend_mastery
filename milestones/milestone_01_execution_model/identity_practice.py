def inspect_objects(first: object, second: object) -> dict[str, bool]:
    """Inspect identity, equality, and type relationships."""
    return {
        "same_object": first is second,
        "equal_value": first == second,
        "same_type": type(first) is type(second),
    }
