import math


def q0_distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def q1_poly1(a, b, x):
    return a * x + b


def q2_poly1_str(a, b):
    return f"{a}x+{b}"


def q3_digit_sum(n):
    n = abs(int(n))
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def q4_filter_dividable(nums, divisor):
    return [num for num in nums if num % divisor == 0]


def q5_poly_n(coeffs, x):
    total = 0
    for power, coeff in enumerate(coeffs):
        total += coeff * (x ** power)
    return total


def q6_poly_n_str(coeffs):
    terms = []
    for power, coeff in enumerate(coeffs):
        if power == 0:
            terms.append(f"{coeff}")
        elif power == 1:
            terms.append(f"{coeff}x")
        else:
            terms.append(f"{coeff}x^{power}")
    return "+".join(terms)


def q7_poly_n_str2(coeffs):
    terms = []
    for power in range(len(coeffs) - 1, -1, -1):
        coeff = coeffs[power]
        if coeff == 0:
            continue
        if power == 0:
            terms.append(f"{coeff}")
        elif power == 1:
            terms.append("x" if coeff == 1 else f"{coeff}x")
        else:
            terms.append(f"x^{power}" if coeff == 1 else f"{coeff}x^{power}")
    return "+".join(terms) if terms else "0"
