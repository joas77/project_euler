# https://projecteuler.net/problem=58

import decimal
import math
from euler_lib.sequences import inf_spiral_seq
from euler_lib.numbers import is_prime

if __name__ == "__main__":
    decimal.getcontext().prec = 5
    prime_ratio = decimal.Decimal(1)
    spiral = inf_spiral_seq()
    i=1
    L = 0
    prime_counter = 0
    while prime_ratio >= decimal.Decimal(0.1) or prime_ratio == 0:
        s = next(spiral)
        if is_prime(s):
            prime_counter += 1
        prime_ratio = decimal.Decimal(prime_counter)/decimal.Decimal(i)
        i+=1
        L = 2 * math.ceil(i/4) + 1 # see problem 28 solution
        print(f"seq: {s},  prime ratio: {prime_ratio}, spiral len: {L}")

    print(f"seq: {s},  prime ratio: {prime_ratio}, spiral len: {L}")
