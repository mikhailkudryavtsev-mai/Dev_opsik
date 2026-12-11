def loot_report(items):
    count = 0
    total = 0
    for coin in items:
        count += 1
        total += coin
    return count, total


if __name__ == "__main__":
    coins = (x for x in [5, 10, 20])
    assistant = iter(coins)
    print(next(assistant))
    print(sum(coins))
    print(list(assistant))

    assert loot_report(iter([5, 10, 20])) == (3, 35)
    assert loot_report(x * 2 for x in range(3)) == (3, 6)
    assert loot_report(iter([])) == (0, 0)
    assert loot_report([0, 0]) == (2, 0)
    assert loot_report([7]) == (1, 7)
    spent = iter([1, 2])
    list(spent)
    assert loot_report(spent) == (0, 0)
