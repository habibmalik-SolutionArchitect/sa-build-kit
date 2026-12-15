"""A tour of Python's built-in types, printed as expression -> value and type."""
reading = 472345                     # int: whole numbers, any size
cases = [
    "reading",
    "reading // 1000, reading % 1000",
    "2 ** 100",
    "0.1 + 0.2",
    "'m³'",
    "len('m³'), len('m³'.encode('utf-8'))",
    "'m³'.encode('utf-8')",
    "b'RV2310' + b'4567'",
    "True + True",
    "None is None",
    "['RV23104567', 'RV23104568']",
    "{'40012345': 'RV23104567'}",
    "(472345, '2026-12-01')",
    "{'customer', 'smart', 'customer'}",
]
for expr in cases:
    value = eval(expr)
    print(f"{expr:<40} -> {value!r:<38} {type(value).__name__}")
