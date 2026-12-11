def clone_inventory(items: list[str]) -> list[str]:
    return list(items)


if __name__ == "__main__":
    bag = ["меч"]
    clone = bag
    coins = 10
    clone_coins = coins
    clone.append("утка")
    clone_coins += 5
    print(bag)
    print(bag is clone)
    print(coins, clone_coins)

    bag = ["меч"]
    copy = clone_inventory(bag)
    copy.append("утка")
    assert bag == ["меч"]
    assert copy == ["меч", "утка"]
    assert copy is not bag
    assert clone_inventory([]) == []
    first = clone_inventory(bag)
    second = clone_inventory(bag)
    assert first == second and first is not second
