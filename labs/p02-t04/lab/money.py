"""Why meter readings and money use Decimal, not float, and why the rounding rule is named."""
from decimal import Decimal, ROUND_HALF_UP

print("float  0.1 + 0.2                 =", 0.1 + 0.2)
print("float  3 * 1.10                  =", 3 * 1.10)
total = 0.0
for _ in range(10):
    total = total + 0.1
print("float  ten 0.1 added in a loop   =", total)
print("float  sum() of the same ten     =", sum([0.1] * 10))
print("float  exact value of 0.1 is", Decimal(0.1))
print("float  round(1.005, 2)           =", round(1.005, 2))
print()
print("Decimal 0.1 + 0.2                =", Decimal("0.1") + Decimal("0.2"))
print("Decimal 3 * 1.10                 =", 3 * Decimal("1.10"))
print("Decimal 1.005, half up to 1p     =", Decimal("1.005").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
print("Decimal 0.125, default rounding  =", Decimal("0.125").quantize(Decimal("0.01")))
print("Decimal 0.125, half up           =", Decimal("0.125").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
litres = 472345
print("Reading 472345 litres in m³      =", Decimal(litres) / 1000)
charge = Decimal("2.0417") * Decimal("31.500")     # £ per m³ × m³ used (illustrative tariff)
print("Charge 31.500 m³ × £2.0417       =", charge)
print("Charge, half up to 1p            =", charge.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
