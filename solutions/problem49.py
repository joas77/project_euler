import itertools
from euler_lib import numbers


if __name__ == "__main__":
    four_digits_primes = set()
    for p in numbers.primes_below(10_000):
        if p >= 1000:
            four_digits_primes.add(p)

    print(len(four_digits_primes))

    for p in four_digits_primes:
        perms = numbers.permutations(p)
        perms_primes = sorted(perms.intersection(four_digits_primes), reverse=True)
        if len(perms_primes) >= 3:
            print(perms_primes)
            diffs = list(p2-p1 for p2, p1 in itertools.pairwise(perms_primes))
            print(diffs)
            print("*"*40)

    print("solution: 296962999629, found by inspection")
