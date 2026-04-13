def remove(n, digit):
    kept , digits = 0, 0
    while n > 0:
        n , last = n // 10 , n % 10
        if last != digit:
            kept += 1
            digits = last * pow(10, kept - 1) + digits
    return digits


def remove(n, digit):
    kept , digits = 0, 0
    while n > 0:
        n , last = n // 10 , n % 10
        if last != digit:
            kept = kept / 10 + last
            digits = digits + 1
    return round(kept * 10 ** (digits - 1))


print(remove(0, 0))