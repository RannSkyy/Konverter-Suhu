def konversi_suhu(nilai: float, dari: str, ke: str) -> float:
    dari = dari.upper()
    ke = ke.upper()

    # Validasi batas fisik (titik nol mutlak = 0 K = -273.15 °C = -459.67 °F)
    if dari == "C" and nilai < -273.15:
        raise ValueError("Suhu Celsius tidak boleh di bawah -273.15 °C.")
    if dari == "F" and nilai < -459.67:
        raise ValueError("Suhu Fahrenheit tidak boleh di bawah -459.67 °F.")
    if dari == "K" and nilai < 0:
        raise ValueError("Suhu Kelvin tidak boleh di bawah 0 K.")

    # Ubah dulu ke Celsius sebagai perantara
    if dari == "C":
        celsius = nilai
    elif dari == "F":
        celsius = (nilai - 32) * 5 / 9
    elif dari == "K":
        celsius = nilai - 273.15
    else:
        raise ValueError("Satuan asal tidak valid. Gunakan C, F, atau K.")

    # Ubah dari Celsius ke satuan tujuan
    if ke == "C":
        return celsius
    elif ke == "F":
        return (celsius * 9 / 5) + 32
    elif ke == "K":
        return celsius + 273.15
    else:
        raise ValueError("Satuan tujuan tidak valid. Gunakan C, F, atau K.")


def main() -> None:
    riwayat: list[str] = []
    satuan_valid = {"C", "F", "K"}

    print("=== KONVERTER SUHU SEDERHANA ===")
    print("Satuan: C (Celsius), F (Fahrenheit), K (Kelvin)\n")

    while True:
        try:
            nilai_input = input("Masukkan nilai suhu (atau ketik 'q' untuk keluar): ").strip()
            if nilai_input.lower() == "q":
                break

            nilai = float(nilai_input)
            dari = input("Dari satuan (C/F/K): ").strip().upper()
            ke = input("Ke satuan (C/F/K): ").strip().upper()

            if dari not in satuan_valid or ke not in satuan_valid:
                print("Error: Satuan harus C, F, atau K.\n")
                continue

            hasil = konversi_suhu(nilai, dari, ke)
            catatan = f"{nilai:.2f} {dari} = {hasil:.2f} {ke}"
            riwayat.append(catatan)
            print(f"Hasil: {catatan}\n")

        except ValueError as err:
            print(f"Error: {err}\n")

    if riwayat:
        print("\n--- Riwayat Konversi ---")
        for i, item in enumerate(riwayat, start=1):
            print(f"{i}. {item}")
    print("Selesai.")


if __name__ == "__main__":
    main()
