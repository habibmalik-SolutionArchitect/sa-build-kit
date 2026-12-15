"""Why meter readings and money use Decimal, not float."""
from decimal import Decimal, ROUND_HALF_UP

print("float  0.1 + 0.2       =", 0.1 + 0.2)
print("float  3 * 1.10        =", 3 * 1.10)
print("float  sum of ten 0.1  =", sum([0.1] * 10))
print("float  exact value of 0.1 is", Decimal(0.1))
print()
print("Decimal 0.1 + 0.2      =", Decimal("0.1") + Decimal("0.2"))
print("Decimal 3 * 1.10       =", 3 * Decimal("1.10"))
litres = 472345
print("Reading in m³          =", Decimal(litres) / 1000)
charge = Decimal("2.0417") * Decimal("31.500")     # £ per m³ × m³ used (illustrative tariff)
print("Charge                 =", charge)
print("Charge, rounded to 1p  =", charge.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
