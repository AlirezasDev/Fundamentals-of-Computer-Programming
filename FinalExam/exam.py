import math


def string_len(s):
    count = 0
    for _ in s:
        count += 1
    return count


def str_cpy(src):
    copied = ""
    for ch in src:
        copied += ch
    return copied


def char_count(s, target):
    count = 0
    for ch in s:
        if ch == target:
            count += 1
    return count


def longest_char_sequence(s, target):
    best = 0
    current = 0
    for ch in s:
        if ch == target:
            current += 1
            if current > best:
                best = current
        else:
            current = 0
    return best


def count_pattern(text, pattern):
    text_len = string_len(text)
    pat_len = string_len(pattern)
    if pat_len == 0 or pat_len > text_len:
        return 0

    count = 0
    for i in range(text_len - pat_len + 1):
        match = True
        for j in range(pat_len):
            if text[i + j] != pattern[j]:
                match = False
                break
        if match:
            count += 1
    return count


def apply(list1, list2, fn, out):
    for a, b in zip(list1, list2):
        out.append(fn(a, b))


class student:
    def __init__(self, student_id, name):
        self.id = student_id
        self.name = name


def change_student_id(s, new_id):
    s.id = new_id


def change_student_name(s, new_name):
    s.name = new_name


def student_tostring(s):
    return f"{s.id}:{s.name}"


def create_student(student_id, name):
    return student(student_id, name)


def cos(x, epsilon):
    total = 0.0
    term = 1.0
    k = 0
    while abs(term) > epsilon / 10.0:
        total += term
        k += 1
        term = -term * (x * x) / ((2 * k - 1) * (2 * k))
    total += term
    return total


def arc_cos(cos_x, epsilon):
    low = 0.0
    high = math.pi
    inner_eps = epsilon / 10.0
    while (high - low) / 2.0 > epsilon / 2.0:
        mid = (low + high) / 2.0
        val = cos(mid, inner_eps)
        if val > cos_x:
            low = mid
        else:
            high = mid
    return (low + high) / 2.0
