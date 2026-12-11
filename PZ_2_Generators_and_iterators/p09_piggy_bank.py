def piggy_bank(start=0):
    balance = start
    command = yield balance
    while True:
        if command == "stop":
            return balance
        if command is not None and balance + command >= 0:
            balance += command
        command = yield balance


if __name__ == "__main__":
    bank = piggy_bank(5)
    assert next(bank) == 5
    assert bank.send(10) == 15
    assert bank.send(-20) == 15
    assert bank.send(-4) == 11
    assert next(bank) == 11
    try:
        bank.send("stop")
    except StopIteration as stop:
        assert stop.value == 11
    else:
        raise AssertionError
    assert next(bank, "закрыто") == "закрыто"

    zero = piggy_bank()
    assert next(zero) == 0
    assert zero.send(0) == 0
    assert zero.send(5) == 5
    assert zero.send(-5) == 0

    quick = piggy_bank(3)
    next(quick)
    try:
        quick.send("stop")
    except StopIteration as stop:
        assert stop.value == 3

    first, second = piggy_bank(1), piggy_bank(100)
    assert next(first) == 1
    assert next(second) == 100
    assert first.send(1) == 2
    assert second.send(-50) == 50

    try:
        piggy_bank().send(10)
    except TypeError as error:
        print(error)
