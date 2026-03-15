def general_kenobi(n):
    if n == 0:
        return 0
    else:
        return n % 10 + general_kenobi(n // 10)
print(general_kenobi(123))
