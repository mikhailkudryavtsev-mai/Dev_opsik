import os
import tempfile


def count_coins(path):
    total = 0
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.strip():
                total += int(line)
        return total


def report(path):
    try:
        return count_coins(path)
    except FileNotFoundError:
        print(f"Файл не найден: {path}")
    except ValueError:
        print(f"В файле {path} есть строка, которая не является числом")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        def write(name, text):
            path = os.path.join(folder, name)
            with open(path, "w", encoding="utf-8") as file:
                file.write(text)
            return path

        coins = write("coins.txt", "120\n80\n\n50\n")
        assert count_coins(coins) == 250
        assert count_coins(write("empty.txt", "")) == 0
        assert count_coins(write("spaces.txt", "  10  \n   \n\t5\n")) == 15
        assert count_coins(write("negative.txt", "10\n-30\n")) == -20
        assert report(write("bad.txt", "120\nпотом посчитаю\n")) is None
        assert report(write("last.txt", "1\n2\nой")) is None
        assert report(os.path.join(folder, "missing.txt")) is None
        assert report(coins) == 250

        with open(coins, encoding="utf-8") as file:
            pass
        assert file.closed

        try:
            with open(coins, encoding="utf-8") as file:
                int("ой")
        except ValueError:
            pass
        assert file.closed
