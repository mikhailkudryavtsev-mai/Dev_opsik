import math


def landing_hits(readings: list[float], target: float) -> list[int]:
    return [
        index
        for index, value in enumerate(readings)
        if math.isclose(value, target, rel_tol=1e-9, abs_tol=1e-12)
    ]


if __name__ == "__main__":
    assert landing_hits([0.1 + 0.2, 0.3001, 0.3], 0.3) == [0, 2]
    assert landing_hits([1e-13, 1e-6], 0.0) == [0]
    assert landing_hits([1e9 + 0.5, 1e9 + 2.0], 1e9) == [0]
    assert landing_hits([], 1.0) == []
    assert landing_hits([-0.3, -0.1 - 0.2], -0.3) == [0, 1]
    assert landing_hits([5.0], 5.0) == [0]
