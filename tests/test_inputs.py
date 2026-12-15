from bigoscope.dynamic.inputs import make_list


def test_make_list_has_n_distinc_numbers():
    assert sorted(make_list(100)) == list(range(100))


def test_make_list_is_shuffled():
    assert make_list(100) != list(range(100))


def test_make_list_same_seed_same_list():
    assert make_list(100) == make_list(100)
