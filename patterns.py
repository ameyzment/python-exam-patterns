import math


def count_negatives(values):
    count = 0
    for v in values:
        if v < 0:
            count += 1
    return count


def digit_count(N, d):
    count = 0
    for n in range(1, N + 1):
        for ch in str(n):
            if ch == str(d):
                count += 1
    return count


def sequence_difference(a, b):
    total = 0
    for i in range(len(a)):
        total += abs(a[i] - b[i])
    return total


def buying_options(prices, amount):
    result = {}
    for item, price in prices.items():
        units = int(amount // price)
        if units >= 1:
            result[item] = units
    return result


def password_analysis(password):
    letters = 0
    digits = 0
    for ch in password:
        if ch.isalpha():
            letters += 1
        elif ch.isdigit():
            digits += 1
    return (letters, digits)
