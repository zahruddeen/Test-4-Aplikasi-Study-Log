from datetime import date, datetime, timedelta

# Warna ANSI sederhana untuk terminal (mudah dipahami pemula)
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"

catatan = []
target_harian = None

def tambah_catatan():
    """Meminta input mapel, topik, dan durasi (menit), lalu menyimpan ke list `catatan` sebagai dictionary."""
    print(f"\n{BOLD}{GREEN}-- Tambah Catatan Belajar --{RESET}")
    mapel = input("Mapel: ").strip()
    topik = input("Topik: ").strip()

    # Validasi durasi sederhana: harus angka bulat positif
    while True:
        durasi_input = input("Durasi belajar (menit): ").strip()
        if not durasi_input.isdigit():
            print(f"{YELLOW}Masukkan durasi dalam angka (menit). Coba lagi.{RESET}")
            continue
        durasi = int(durasi_input)
        if durasi <= 0:
            print(f"{YELLOW}Durasi harus lebih besar dari 0. Coba lagi.{RESET}")
            continue
        break

    # Simpan sebagai dict yang mudah dipahami pemula, termasuk tanggal pencatatan
    catatan.append({
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi,
        "tanggal": date.today().isoformat(),
    })

    print(f"{GREEN}Catatan ditambahkan:{RESET} {mapel} - {topik} ({durasi} menit) pada {date.today().isoformat()}")


def lihat_catatan():
    """Menampilkan semua catatan belajar secara rapi. Jika kosong, tampilkan pesan yang sesuai."""
    print(f"\n{BOLD}{CYAN}-- Daftar Catatan Belajar --{RESET}")
    if not catatan:
        print(f"{YELLOW}Belum ada catatan.{RESET} Silakan tambahkan catatan dulu ({MAGENTA}menu 1{RESET}).")
        return

    for i, c in enumerate(catatan, start=1):
        print(f"{MAGENTA}{i}{RESET}. {c['mapel']} - {c['topik']} ({c['durasi']} menit) [{c.get('tanggal')}]")

    print(f"\nTotal catatan: {len(catatan)}")


def total_waktu():
    """Menghitung total durasi dari semua catatan dan menampilkannya.

    Menampilkan hasil dalam menit dan juga format jam:menit untuk kemudahan.
    """
    print(f"\n{BOLD}{CYAN}-- Total Waktu Belajar --{RESET}")
    if not catatan:
        print(f"{YELLOW}Belum ada catatan.{RESET} Total waktu: 0 menit.")
        return

    total = sum(c.get('durasi', 0) for c in catatan)
    jam = total // 60
    menit = total % 60

    if jam > 0:
        print(f"{BOLD}Total waktu belajar:{RESET} {total} menit ({jam} jam {menit} menit)")
    else:
        print(f"{BOLD}Total waktu belajar:{RESET} {total} menit")

    # Bandingkan dengan target harian jika diset
    if target_harian is not None:
        print(f"Target harian: {MAGENTA}{target_harian} menit{RESET}")
        if total >= target_harian:
            print(f"{GREEN}{BOLD}Selamat! Anda telah mencapai atau melebihi target harian 🎉{RESET}")
        else:
            sisa = target_harian - total
            print(f"{YELLOW}Sisa waktu untuk mencapai target: {sisa} menit{RESET}")


def set_target():
    """Meminta user memasukkan target harian dalam menit (bilangan bulat positif)."""
    print(f"\n{BOLD}{GREEN}-- Atur Target Harian --{RESET}")
    while True:
        t_input = input("Masukkan target harian (menit): ").strip()
        if not t_input.isdigit():
            print(f"{YELLOW}Masukkan angka (menit). Coba lagi.{RESET}")
            continue
        t = int(t_input)
        if t <= 0:
            print(f"{YELLOW}Target harus lebih besar dari 0. Coba lagi.{RESET}")
            continue
        break
    global target_harian
    target_harian = t
    print(f"{GREEN}Target harian diset:{RESET} {target_harian} menit")


def ringkasan_mingguan():
    """Menampilkan ringkasan 7 hari terakhir: total menit, per hari, dan per mapel."""
    print(f"\n{BOLD}{CYAN}-- Ringkasan Mingguan (7 hari terakhir) --{RESET}")
    if not catatan:
        print(f"{YELLOW}Belum ada catatan.{RESET}")
        return
    today = date.today()
    start = today - timedelta(days=6)  # 7 hari termasuk hari ini

    # Pilih catatan yang memiliki tanggal dan termasuk dalam rentang 7 hari terakhir
    minggu = []
    for c in catatan:
        tstr = c.get("tanggal")
        if not tstr:
            continue
        try:
            d = datetime.fromisoformat(tstr).date()
        except Exception:
            continue
        if start <= d <= today:
            minggu.append(c)

    if not minggu:
        print("Tidak ada catatan di 7 hari terakhir.")
        return

    total = sum(c.get("durasi", 0) for c in minggu)
    print(f"Total waktu minggu ini (termasuk hari ini): {total} menit")

    # Ringkasan per hari
    per_hari = {}
    for c in minggu:
        d = c.get("tanggal")
        per_hari[d] = per_hari.get(d, 0) + c.get("durasi", 0)

    print("\nWaktu per hari:")
    for d in sorted(per_hari):
        print(f"- {d}: {per_hari[d]} menit")

    # Ringkasan per mapel
    per_mapel = {}
    for c in minggu:
        m = c.get("mapel", "(tidak ada)")
        per_mapel[m] = per_mapel.get(m, 0) + c.get("durasi", 0)

    print("\nWaktu per mapel:")
    for m, t in per_mapel.items():
        print(f"- {m}: {t} menit")


def menu():
    print(f"\n{BOLD}{CYAN}=== Study Log App ==={RESET}")
    print(f"{MAGENTA}1{RESET}. {BOLD}Tambah catatan belajar{RESET}")
    print(f"{MAGENTA}2{RESET}. Lihat catatan belajar")
    print(f"{MAGENTA}3{RESET}. Total waktu belajar")
    print(f"{MAGENTA}4{RESET}. Atur target harian")
    print(f"{MAGENTA}5{RESET}. Ringkasan mingguan")
    print(f"{MAGENTA}6{RESET}. {RED}Keluar{RESET}")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        set_target()
    elif pilihan == "5":
        ringkasan_mingguan()
    elif pilihan == "6":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("Pilihan tidak valid")


