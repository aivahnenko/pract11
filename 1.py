for n in range(1, 14):
    for k in range(1, 13):
        rest = 365 - 28 * n - 30 * k
        if rest <= 0:
            continue
        if rest % 31 == 0:
            m = rest // 31
            if m >= 1:
                print(f'n = {n}, k = {k}, m = {m}')