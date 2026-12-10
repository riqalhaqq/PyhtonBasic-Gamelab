hitung = 0
sum = 0

print("=" * 60)
print("    Program Hitung Bilangan habis dibagi 3 dan 5 [1-100]")
print("=" * 60)

for idx, bil in enumerate(range(1, 101)):
    if bil % 3 == 0 and bil % 5 == 0:
        print(f"Bilangan pada index ke- {idx} habis dibagi 3 dan 5 adalah {bil}")
        hitung += 1
        sum += bil

print("=" * 60)
print(f"Banyak Bilangan yang habis dibagi 3 dan 5 adalah  {hitung}")
print(f"jumlah dari semua bilangan habis dibagi 3 dan 5 adalah {sum}")