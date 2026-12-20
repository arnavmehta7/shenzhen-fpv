def axis(y):
    return -398 - 0.012 * (y - 480)


def side(y):
    return 361.5 + (y + 523) * 0.022


def skip(y):
    return any(abs(y - k) < 19 for k in (806, 594, 283, 49, -60, -282))
