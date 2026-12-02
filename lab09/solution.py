import numpy as np


def make_hours() -> list[int]:
    return np.arange(0, 22, 3).tolist()
