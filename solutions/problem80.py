import decimal
import math
from euler_lib import numbers

def sum_decimals(d:decimal.Decimal, digits=100):
    digits = d.as_tuple().digits[:digits]
    return sum(digits)

def dec_is_integer(d:decimal.Decimal) -> bool:
    return float(d).is_integer()

if __name__ == "__main__":
    decimal.getcontext().prec = 110
    N=100
    decimals = 100
    sumdecs = 0
    for n in range(2, N+1):
        ndec = decimal.Decimal(n)
        ndec_sqrt = ndec.sqrt()
        print(f"sqrt({n}) = {ndec_sqrt}")
        if not dec_is_integer(ndec_sqrt):
            sumdecs += sum_decimals(ndec_sqrt)

    print(sumdecs)
