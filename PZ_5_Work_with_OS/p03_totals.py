import os
import tempfile


def totals(path):
    result = {}
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            text = line.strip()
            if not text or text.startswith("#"):
                continue
            parts = text.split(";")
            if len(parts) != 2:
                raise ValueError(f"строка {number}")
            label = parts[0].strip()
            if not label:
                raise ValueError(f"строка {number}")
            try:
                amount = int(parts[1].strip())
            except ValueError:
                raise ValueError(f"строка {number}") from None
            result[label] = result.get(label, 0) + amount
    return result


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        def write(text):
            path = os.path.join(folder, "events.txt")
            with open(path, "w", encoding="utf-8") as file:
                file.write(text)
            return path

        path = write("# смена\nсевер;8\nюг;2\nсевер;-2\n")
        assert totals(path) == {"север": 6, "юг": 2}

        assert totals(write("")) == {}
        assert totals(write("\n  \n# x\n")) == {}
        assert totals(write("a;5\na;-5\n")) == {"a": 0}
        assert totals(write("  a ; 3  \n   # c\n")) == {"a": 3}

        for bad, line in [
            ("# смена\nсевер;8\nюг;ой\n", 3),
            ("a;1;2\n", 1),
            ("a;;1\n", 1),
            ("a\n", 1),
            (";5\n", 1),
            ("\n\nb;\n", 3),
        ]:
            try:
                totals(write(bad))
            except ValueError as error:
                assert str(error) == f"строка {line}", (bad, str(error))
            else:
                raise AssertionError(bad)
