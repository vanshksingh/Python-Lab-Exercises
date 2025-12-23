def is_prime(n: int) -> bool:
    """Return True if n is prime."""
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def fibonacci(count: int) -> list[int]:
    """Return first `count` Fibonacci numbers."""
    if count <= 0:
        return []
    seq = [0, 1]
    while len(seq) < count:
        seq.append(seq[-1] + seq[-2])
    return seq[:count]
