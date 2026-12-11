class CryMeta(type):
    def __new__(mcls, name, bases, namespace, **kwargs):
        if namespace.get("abstract", False) is not True:
            cry = namespace.get("battle_cry")
            if not isinstance(cry, str) or not cry.strip():
                raise TypeError(f"класс {name} должен объявить battle_cry")
        return super().__new__(mcls, name, bases, namespace, **kwargs)


class Boss(metaclass=CryMeta):
    abstract = True


class Dragon(Boss):
    battle_cry = "Верните мои дедлайны!"


if __name__ == "__main__":
    assert type(Dragon) is CryMeta
    assert type(Dragon()) is Dragon

    def fails(build):
        try:
            build()
        except TypeError:
            return True
        return False

    def make_silent():
        class Silent(Dragon):
            pass

    def make_blank():
        class Blank(Boss):
            battle_cry = "   "

    def make_number():
        class Number(Boss):
            battle_cry = 42

    assert fails(make_silent)
    assert fails(make_blank)
    assert fails(make_number)

    class Base(Boss):
        abstract = True

    class Child(Base):
        battle_cry = "Вперёд!"

    assert Child.battle_cry == "Вперёд!"
