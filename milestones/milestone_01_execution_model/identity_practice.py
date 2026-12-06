def inspect_objects(first: object, second: object) -> dict[str, bool]:
    return {
        "same_object": first is second,
        "equal_value": first == second,
        "same_type": type(first) is type(second),
    }
