from identity_practice import inspect_objects


def test_result_contract():
    """Check that the result has the expected keys and boolean values."""
    res = inspect_objects(1, 1)
    assert set(res) == {
        "same_object",
        "equal_value",
        "same_type",
    }
    assert all(isinstance(v, bool) for v in res.values())


def test_same_object():
    """Check identity, equality, and type for the same object."""
    obj = [1, 2, 3]
    res = inspect_objects(obj, obj)
    assert res == {
        "same_object": True,
        "equal_value": True,
        "same_type": True,
    }


def test_distinct_equal_object():
    """Check equal values held by distinct objects of the same type."""
    a = [1, 2, 3]
    b = [1, 2, 3]
    res = inspect_objects(a, b)
    assert res == {
        "same_object": False,
        "equal_value": True,
        "same_type": True,
    }


def test_distinct_unequal_object():
    """Check unequal values held by distinct objects of the same type."""
    a = [1, 2]
    b = [3, 4]
    res = inspect_objects(a, b)
    assert res == {
        "same_object": False,
        "equal_value": False,
        "same_type": True,
    }


def test_numeric_cross_type_equality():
    """Check that equal numeric values can have different types."""
    res = inspect_objects(1, 1.0)
    assert res == {
        "same_object": False,
        "equal_value": True,
        "same_type": False,
    }


def test_list_tuple_inequality():
    """Check that matching contents do not make a list equal to a tuple."""
    res = inspect_objects([1, 2, 3], (1, 2, 3))
    assert res == {
        "same_object": False,
        "equal_value": False,
        "same_type": False,
    }


def test_string_integer_inequality():
    """Check that a numeric string is not equal to an integer."""
    res = inspect_objects("1", 1)
    assert res == {
        "same_object": False,
        "equal_value": False,
        "same_type": False,
    }


def test_none_identity():
    """Check that None is identical, equal, and the same type as itself."""
    res = inspect_objects(None, None)
    assert res == {"same_object": True, "equal_value": True, "same_type": True}
