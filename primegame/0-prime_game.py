#!/usr/bin/python3
import math

MARIA = 0
BEN = 1


def isPrime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    limit = math.isqrt(n)
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True


def round(n):
    primes = []
    for prime_guess in range(n):
        if isPrime(prime_guess):
            primes.append(prime_guess)

    if not primes or len(primes) % 2 == 0:
        return BEN
    return MARIA


def isWinner(x, nums):
    maria_wins = 0
    ben_wins = 0
    for i in range(x):
        if round(nums[i]) == MARIA:
            maria_wins += 1
        else:
            ben_wins += 1
    return "Maria" if maria_wins > ben_wins else "Ben"


if __name__ == "__main__":
    print("Winner: {}".format(isWinner(5, [2, 5, 1, 4, 3])))
