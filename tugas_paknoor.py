import random

level = 1
main_lagi = "y"

while main_lagi.lower() == "y":
    print("\n=== LEVEL", level, "===")

    # Setting level
    max_angka = level * 100
    kesempatan = 14

    angka_rahasia = random.randint(1, max_angka)

    print(f"Tebak angka antara 1 sampai {max_angka}")
    print(f"Kesempatan menebak: {kesempatan}")

    while kesempatan > 0:
        tebakan = int(input("Masukkan tebakan Anda: "))

        if tebakan == angka_rahasia:
            print("🎉 BENAR! Anda naik level!")
            level += 1
            break
        elif tebakan < angka_rahasia:
            print("Terlalu kecil!")
        else:
            print("Terlalu besar!")

        kesempatan -= 1
        print("Sisa kesempatan:", kesempatan)

    if kesempatan == 0:
        print("❌ Kesempatan habis!")
        print("Angka yang benar:", angka_rahasia)
        level = 1  # reset level

    main_lagi = input("Main lagi? (y/n): ")

print("Terima kasih sudah bermain 😊")