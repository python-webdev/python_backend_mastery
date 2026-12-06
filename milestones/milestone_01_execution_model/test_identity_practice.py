from identity_practice import inspect_objects


def test_result_contract():
    res = inspect_objects(1, 1)
    assert list(res.keys()) == ["same_object", "equal_value", "same_type"]
    assert all(isinstance(v, bool) for v in res.values())


def test_same_object():
    obj = [1, 2, 3]
    res = inspect_objects(obj, obj)
    assert res == {
        "same_object": True,
        "equal_value": True,
        "same_type": True,
    }


def test_distinct_equal_object():
    a = [1, 2, 3]
    b = [1, 2, 3]
    res = inspect_objects(a, b)
    assert res == {
        "same_object": False,
        "equal_value": True,
        "same_type": True,
    }


def test_distinct_unequal_object():
    a = [1, 2]
    b = [3, 4]
    res = inspect_objects(a, b)
    assert res == {
        "same_object": False,
        "equal_value": False,
        "same_type": True,
    }


def numeric_cross_type_equality():
    res = inspect_objects(1, 1.0)
    assert res == {
        "same_object": False,
        "equal_value": True,
        "same_type": False,
    }


def test_list_tuple_inequality():
    res = inspect_objects([1, 2, 3], (1, 2, 3))
    assert res == {
        "same_object": False,
        "equal_value": False,
        "same_type": False,
    }


def test_string_integer_inequality():
    res = inspect_objects("1", 1)
    assert res == {
        "same_object": False,
        "equal_value": False,
        "same_type": False,
    }


def test_none_identity():
    res = inspect_objects(None, None)
    assert res == {"same_object": True, "equal_value": True, "same_type": True}
