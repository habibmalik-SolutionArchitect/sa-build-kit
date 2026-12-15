def to_m3(litres: int) -> str:
    return f"{litres // 1000}.{litres % 1000:03d}"

print(to_m3(472345))
