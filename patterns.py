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


class Container:
    def __init__(self, capacity):
        self.capacity = capacity
        self.amount = 0

    def fill(self, amount):
        actual = min(amount, self.capacity - self.amount)
        self.amount += actual
        return actual

    def remove(self, amount):
        actual = min(amount, self.amount)
        self.amount -= actual
        return actual

    def __str__(self):
        return f"Container: {self.amount}/{self.capacity}"


class CardPlayer:
    def __init__(self, hand):
        self.hand = hand
        self.points = 0

    def play(self, opponent_card):
        winning = [card for card in self.hand if card > opponent_card]
        if winning:
            card = min(winning)
            self.points += card + opponent_card
        else:
            card = min(self.hand)
        self.hand.remove(card)
        return self.points
