

def computeKashi(gamma, n, a, prev_R=0):
    an = a[-1]
    n += 1
    a2n = 0
    for i in range(0, n + 1):
        j = n - i
        a2n += a[i] * a[j]

    a3n = 0
    for i in range(0, n + 1):
        j = n - i
        a3n += (a[i] * a[i]) * a[j]

    gamma = gamma / n
    anext = (a3n - a2n + gamma) / n
    a.append(anext)
    R = abs(an / anext)

    print(f"n={n:3d}  an={an: .10e}  a2n={a2n: .10e}  a3n={a3n: .10e}  gamma={gamma: .10e}  anext={anext: .10e}  R={R:.10f}")

    # Проверка точности: 5 знаков после запятой
    if abs(R - prev_R) < 0.00001:
        return gamma, n, a, R
    if n >= 200:
        return gamma, n, a, R

    return computeKashi(gamma, n, a, R)


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    n = 0
    a = [0.5, 0.075]
    an = 0.5
    a2n = 0.25
    a3n = 0.125
    gamma0 = 0.2
    a1 = 0.075
    R = an / a1

    print(f"n={n:3d}  an={an: .10e}  a2n={a2n: .10e}  a3n={a3n: .10e}  gamma={gamma0: .10e}  anext={a1: .10e}  R={R:.10f}")
    result = computeKashi(gamma0, n, a, R)
    print(f"\nРадиус сходимости R = {result[3]:.5f} при n = {result[1]}")

