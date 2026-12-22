from normalize import normal_form, parse


def test_forms():
    r = frozenset("ABC")
    assert normal_form(r, parse("A->B; B->C")) == "2NF"
    assert normal_form(r, parse("A->B,C")) == "BCNF"
    assert normal_form(r, parse("A,B->C; C->B")) == "3NF"
    assert normal_form(r, parse("A->C")) == "1NF"
