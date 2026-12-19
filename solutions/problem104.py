import sys
from euler_lib import sequences

def get_last_digits(n:int, digits:int):
    return n % int(10**digits)

def get_first_digits(n:int, digits:int):
    return n // int(10**digits)

def digits_to_set(digits:int):
    digits = str(digits)
    return {int(d) for d in digits}

def solution():
    sys.set_int_max_str_digits(100_000)
    digits_1_9 = set(range(1,10))
    for k, f in enumerate(sequences.fib_gen(), start=1):
        start_digits = get_first_digits(f, 9)
        last_digits = get_last_digits(f, 9)
        pandigital_start = False
        pandigital_end = False
        if digits_to_set(start_digits) == digits_1_9:
            print(f"F_{k} start digits are 1-9 pandigital")
            pandigital_start = True
        if digits_to_set(last_digits) == digits_1_9:
            print(f"F_{k} end digits are 1-9 pandigital")
            pandigital_end = True

        if pandigital_start and pandigital_end:
            print(f"F_{k} start and end digits are pandigital")
            break

if __name__ == "__main__":
    solution()
