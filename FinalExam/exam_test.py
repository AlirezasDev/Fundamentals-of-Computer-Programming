import math
import exam


def test_q0_string_len():
    assert exam.string_len("123456") == 6
    assert exam.string_len("abcd0") == 5
    assert exam.string_len("") == 0
    assert exam.string_len("00000") == 5


def test_q1_str_cpy():
    pch1 = "123456"
    pch1_copy = exam.str_cpy(pch1)
    assert pch1_copy == "123456"
    pch1 = "a23456"
    assert pch1_copy == "123456"

    pch1 = "aabbccdw"
    pch1_copy = exam.str_cpy(pch1)
    assert pch1_copy == "aabbccdw"
    pch1 = "aab1ccdw"
    assert pch1_copy == "aabbccdw"


def test_q2_char_count():
    assert exam.char_count("ababa", "a") == 3
    assert exam.char_count("ababa", "b") == 2
    assert exam.char_count("123412340", "1") == 2
    assert exam.char_count("123412340", "0") == 1
    assert exam.char_count("123412340", "a") == 0


def test_q3_longest_char_sequence():
    assert exam.longest_char_sequence("abbbbaa", "a") == 2
    assert exam.longest_char_sequence("abbbbaa", "b") == 4
    assert exam.longest_char_sequence("aaaabaa", "a") == 4
    assert exam.longest_char_sequence("aaaababaa", "a") == 4
    assert exam.longest_char_sequence("aaaababaa", "b") == 1
    assert exam.longest_char_sequence("abababababa", "b") == 1


def test_q4_count_pattern():
    assert exam.count_pattern("aba", "ab") == 1
    assert exam.count_pattern("alibcalidefali", "ali") == 3
    assert exam.count_pattern("101101", "101") == 2
    assert exam.count_pattern("101010101", "101") == 4


def sub(a, b):
    return a - b


def add(a, b):
    return a + b


def test_q5_function_pointer():
    list1 = [1, 3, 2, 5, 4]
    list2 = [1, 2, 0, 2, 0]
    sub_expected = [0, 1, 2, 3, 4]
    add_expected = [2, 5, 2, 7, 4]
    sub_actual = []
    add_actual = []

    exam.apply(list1, list2, sub, sub_actual)
    assert sub_actual == sub_expected

    exam.apply(list1, list2, add, add_actual)
    assert add_actual == add_expected

    list1 = [0, 2, 5]
    list2 = [1, 3, 2]
    sub_expected = [-1, -1, 3]
    add_expected = [1, 5, 7]
    sub_actual = []
    add_actual = []

    exam.apply(list1, list2, sub, sub_actual)
    assert sub_actual == sub_expected

    exam.apply(list1, list2, add, add_actual)
    assert add_actual == add_expected


def test_q6_change_student():
    s = exam.student("98521121", "Zhila Arghavan")
    new_id = "98521122"
    exam.change_student_id(s, new_id)
    assert new_id == s.id

    new_name = "Ali Mardani"
    exam.change_student_name(s, new_name)
    assert new_name == s.name

    new_id = "96000001"
    exam.change_student_id(s, new_id)
    assert new_id == s.id

    new_name = "Homa Sarbaz"
    exam.change_student_name(s, new_name)
    assert new_name == s.name


def test_q7_student_tostring():
    s = exam.student("98521121", "Zhila Arghavan")
    assert exam.student_tostring(s) == "98521121:Zhila Arghavan"

    s = exam.student("98522321", "Keykhosro Ghobadi")
    assert exam.student_tostring(s) == "98522321:Keykhosro Ghobadi"


def test_q8_create_student():
    student_id = "98521121"
    name = "Zhila Arghavan"
    ps = exam.create_student(student_id, name)
    assert student_id == ps.id
    assert name == ps.name

    student_id = "98522321"
    name = "Keykhosro Ghobadi"
    ps = exam.create_student(student_id, name)
    assert student_id == ps.id
    assert name == ps.name


def test_q10_test_cos():
    epsilon = 0.001
    x = math.pi / 2
    assert abs(exam.cos(x, epsilon) - math.cos(x)) <= epsilon

    x = math.pi / 3
    assert abs(exam.cos(x, epsilon) - math.cos(x)) <= epsilon


def test_q11_test_arc_cos():
    epsilon = 0.001
    cos_x = 0.5
    assert abs(exam.arc_cos(cos_x, epsilon) - math.acos(cos_x)) <= epsilon

    cos_x = 0.3
    assert abs(exam.arc_cos(cos_x, epsilon) - math.acos(cos_x)) <= epsilon
