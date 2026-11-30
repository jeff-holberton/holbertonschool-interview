#!/usr/bin/python3
"""Prime Game"""

MARIA = 0
BEN = 1


def isqrt(n: int) -> int:
    """Function that returns the sqrt of a number rounded down"""
    if n < 0:
        raise ValueError("isqrt() argument must be nonnegative")
    if n == 0:
        return 0
    
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def isPrime(n):
    """Function that checks if a number is prime"""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    limit = isqrt(n)
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True


def round(n):
    """Function for each round of the game"""
    primes = []
    for prime_guess in range(1, n + 1):
        if isPrime(prime_guess):
            primes.append(prime_guess)
    if not primes or len(primes) % 2 == 0:
        return BEN
    return MARIA


def isWinner(x, nums):
    """Function that determines the winner"""
    maria_wins = 0
    ben_wins = 0
    for i in range(x):
        if round(nums[i]) == MARIA:
            maria_wins += 1
        else:
            ben_wins += 1
    if ben_wins > maria_wins:
        return "Ben"
    if maria_wins > ben_wins:
        return "Maria"
    return None


if __name__ == "__main__":
    print("Winner: {}".format(isWinner(10, [5, 5, 5, 5, 5, 2, 2, 2, 2, 2])))
