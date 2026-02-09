import time
import random

# ============================================================================
# PENGATURAN WARNA DAN ASCII ART
# ============================================================================

# ASCII Art untuk menang
WIN_ART = """
    ⚔️  KAMU MENANG! ⚔️
    
      +++    +++
     +++++  +++++
    ++++++++++++++
     +++++++++++++
      ++++++++++++
       +++++++++++
        +++++++++++
         +++++++++
         +++  +++
         +++  +++
"""

# ASCII Art untuk kalah
LOSE_ART = """
    💀 GAME OVER - KAMU KALAH 💀
    
        ___
       [   ]
       ]---[
      /|   |\ 
       |   |
      /|   |\ 
       |   |
      / \\ / \\
    [_______]
"""

# ============================================================================
# FUNGSI UTAMA
# ============================================================================

def tampilkan_teks_dramatis(teks, kecepatan=0.05):
    """
    Menampilkan teks dengan jeda per karakter untuk efek dramatis.
    
    Args:
        teks (str): Teks yang akan ditampilkan
        kecepatan (float): Jeda per karakter dalam detik
    """
    for karakter in teks:
        print(karakter, end='', flush=True)
        time.sleep(kecepatan)
    print()  # Baris baru di akhir


def tampilkan_status_nyawa(nyawa):
    """
    Menampilkan status nyawa pemain dalam format visual.
    
    Args:
        nyawa (int): Jumlah nyawa pemain
    """
    persentase = nyawa // 10
    bar = "❤️ " * persentase + "🖤 " * (10 - persentase)
    print(f"\n[NYAWA: {nyawa}/100] {bar}\n")


def tampilkan_pilihan(pilihan1, pilihan2):
    """
    Menampilkan dua pilihan untuk pemain.
    
    Args:
        pilihan1 (str): Teks pilihan pertama
        pilihan2 (str): Teks pilihan kedua
    
    Returns:
        str: Pilihan pemain ('1' atau '2')
    """
    print(f"[1] {pilihan1}")
    print(f"[2] {pilihan2}")
    
    while True:
        pilihan = input("\nPilihan Anda (1/2): ").strip()
        if pilihan in ['1', '2']:
            return pilihan
        print("❌ Masukan tidak valid! Pilih 1 atau 2.")


def gunakan_random_event(pesan_sukses, pesan_gagal, peluang_sukses=50):
    """
    Menjalankan event dengan randomness.
    
    Args:
        pesan_sukses (str): Pesan jika berhasil
        pesan_gagal (str): Pesan jika gagal
        peluang_sukses (int): Persentase peluang sukses (0-100)
    
    Returns:
        bool: True jika sukses, False jika gagal
    """
    hasil = random.randint(1, 100) <= peluang_sukses
    
    if hasil:
        tampilkan_teks_dramatis(pesan_sukses)
        return True
    else:
        tampilkan_teks_dramatis(pesan_gagal)
        return False


# ============================================================================
# BAGIAN-BAGIAN CERITA
# ============================================================================

def cerita_awal(nyawa):
    """
    Cerita pembuka game.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis("\n" + "="*60)
    tampilkan_teks_dramatis("🏰 PENJELAJAH ISTANA TERKUTUK 🏰")
    tampilkan_teks_dramatis("="*60)
    
    tampilkan_teks_dramatis(
        "\nKamu adalah seorang penjelajah petualang yang terkenal. "
        "Suatu hari, seorang penduduk desa datang memohon bantuanmu..."
    )
    time.sleep(0.5)
    
    tampilkan_teks_dramatis(
        "\n'Tolong kami! Istana di atas bukit telah dikutuk. "
        "Putri desa kami hilang di sana tiga hari yang lalu. "
        "Jika kamu berhasil menyelamatkannya, kami akan memberikan harta karun!'"
    )
    time.sleep(0.5)
    
    tampilkan_teks_dramatis(
        "\nKamu memandang istana di kejauhan. Bangunan tua itu terlihat gelap dan menakutkan. "
        "Dari celah-celah jendela, terlihat cahaya aneh berwarna biru hijau..."
    )
    time.sleep(0.5)
    
    tampilkan_status_nyawa(nyawa)
    
    pilihan = tampilkan_pilihan(
        "Langsung masuk melalui pintu utama yang besar",
        "Mencari celah di tembok belakang istana"
    )
    
    if pilihan == '1':
        return cerita_pintu_utama(nyawa)
    else:
        return cerita_tembok_belakang(nyawa)


def cerita_pintu_utama(nyawa):
    """
    Cerita: Memasuki melalui pintu utama.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu melangkah maju dengan berani menuju pintu utama. "
        "Pintu itu sangat besar, terbuat dari kayu gelap dengan ukiran tulang belulang."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nTerdengar suara gemuruh saat kamu mendorong pintu... "
        "Tiba-tiba, cahaya biru menyambar dari dalam! ⚡"
    )
    time.sleep(0.3)
    
    # Event random: apa yang terjadi?
    hasil = gunakan_random_event(
        pesan_sukses="Cahaya tersebut hilang. Kamu berhasil lolos dari sengatan ajaib!\n"
                     "Kamu mendapat MEDALI PERLINDUNGAN (+10 nyawa bonus!)",
        pesan_gagal="DZZZT! Cahaya membara menghampiri tubuhmu!\n"
                    "Kamu terpanggang oleh energi mistis. Nyawa berkurang 20!",
        peluang_sukses=50
    )
    
    if hasil:
        nyawa = min(nyawa + 10, 100)  # Bonus nyawa, maksimal 100
    else:
        nyawa -= 20
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nKamu memasuki ruang utama istana. Di sini ada dua koridor gelap:"
    )
    time.sleep(0.3)
    tampilkan_teks_dramatis(
        "- Koridor kiri berbau busuk dan terlihat ada kesejatian di tingkat bawah"
    )
    time.sleep(0.2)
    tampilkan_teks_dramatis(
        "- Koridor kanan asri tetapi terdengar teriakan perempuan dari kejauhan"
    )
    time.sleep(0.2)
    
    pilihan = tampilkan_pilihan(
        "Masuki koridor kiri (berbau busuk)",
        "Masuki koridor kanan (menuju teriakan)"
    )
    
    if pilihan == '1':
        return cerita_koridor_kiri(nyawa)
    else:
        return cerita_koridor_kanan(nyawa)


def cerita_tembok_belakang(nyawa):
    """
    Cerita: Masuk melalui tembok belakang.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu memilih rute yang lebih hati-hati. "
        "Kamu menyelusuri tembok belakang istana sambil mencari celah."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nAkhirnya kamu menemukan jendela yang rusak. "
        "Kamu masuk melalui sana, namun... CRACK! 🪟"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Kaca pecah berserakan. Jarimu terpotong dan berdarah. Nyawa berkurang 20!"
    )
    nyawa -= 20
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nKamu berada di ruang gelap yang penuh debu. "
        "Matamu perlahan terbiasa dengan kegelapan. "
        "Terlihat ada mayat skeleton di sudut ruangan... dan kunci emas di tangannya!"
    )
    time.sleep(0.3)
    
    pilihan = tampilkan_pilihan(
        "Ambil kunci emas dari tangan skeleton",
        "Jangan ambil, lanjut ke pintu selanjutnya"
    )
    
    if pilihan == '1':
        return cerita_ambil_kunci(nyawa)
    else:
        return cerita_tidak_ambil_kunci(nyawa)


def cerita_koridor_kiri(nyawa):
    """
    Cerita: Masuki koridor kiri yang berbau busuk.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu melangkah ke koridor kiri yang sunyi. "
        "Baunya semakin menyengat saat kamu semakin dalam."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nTiba-tiba, kalajengking raksasa keluar dari celah dinding! 🦂"
    )
    time.sleep(0.3)
    
    # Event random: bisa lolos atau tergigit
    hasil = gunakan_random_event(
        pesan_sukses="Kamu mengeluarkan pedang dan berhasil mengusir kalajengking! "
                     "Monster itu kabur ke kegelapan.",
        pesan_gagal="Kalajengking menggigitmu dengan cepat! SSSIIITTT! 🦂\n"
                    "Bisa berbahaya untuk petualang. Nyawa berkurang 20!",
        peluang_sukses=60
    )
    
    if not hasil:
        nyawa -= 20
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nKamu lanjut menelusuri koridor dan menemukan pintu besi tertutup. "
        "Di dekatnya ada panel dengan tiga tombol berwarna: MERAH, BIRU, dan HIJAU."
    )
    time.sleep(0.3)
    
    pilihan = tampilkan_pilihan(
        "Tekan tombol MERAH (paling mencolok)",
        "Tekan tombol BIRU (warna langit/tenang)"
    )
    
    if pilihan == '1':
        return cerita_tombol_merah(nyawa)
    else:
        return cerita_tombol_biru(nyawa)


def cerita_koridor_kanan(nyawa):
    """
    Cerita: Masuki koridor kanan menuju teriakan.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu mengikuti suara teriakan yang memilukan. "
        "Koridor kanan ternyata dipenuhi cahaya lilin aneh yang bergerak-gerak sendiri."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nKamu bertemu dengan dua roh pengganggu! 👻 👻"
    )
    time.sleep(0.3)
    
    # Event random: bisa dipukul atau menang
    hasil = gunakan_random_event(
        pesan_sukses="Kamu mengucapkan mantra pelindung yang kuat! "
                     "Roh-roh itu terbang menjauh menjerit.",
        pesan_gagal="Roh-roh itu menyerang dengan energi gelap! 💀\n"
                    "Kamu terpukul mundur. Nyawa berkurang 20!",
        peluang_sukses=55
    )
    
    if not hasil:
        nyawa -= 20
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nRuangan menjadi tenang. Kamu melihat pintu emas di ujung koridor. "
        "Teriakan putri semakin jelas datang dari balik pintu itu."
    )
    time.sleep(0.3)
    
    pilihan = tampilkan_pilihan(
        "Membuka pintu emas langsung",
        "Mencari cara lain memasuki ruangan (mencari kunci)"
    )
    
    if pilihan == '1':
        return cerita_buka_pintu_langsung(nyawa)
    else:
        return cerita_cari_kunci_alternatif(nyawa)


def cerita_ambil_kunci(nyawa):
    """
    Cerita: Mengambil kunci emas dari skeleton.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu mendekati skeleton dan menggenggam kunci emas. "
        "Menjelang tanganmu menyentuhnya..."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Skeleton tiba-tiba berdiri! Matanya menyala merah! 💀☠️"
    )
    time.sleep(0.3)
    
    # Event random: bisa lari atau bertarung
    hasil = gunakan_random_event(
        pesan_sukses="Kamu berlari cepat keluar ruangan sebelum skeleton menangkapmu! "
                     "Untung-untungan yang bagus!",
        pesan_gagal="Skeleton mencengkerammu dengan tangan tulang! AAAARRGH! 💀\n"
                    "Kamu nyaris terjebak. Nyawa berkurang 20!",
        peluang_sukses=65
    )
    
    if not hasil:
        nyawa -= 20
    
    tampilkan_teks_dramatis("\nTapi kamu berhasil menjarah KUNCI EMAS! 🔑")
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nKamu melanjutkan perjalanan dengan kunci emas di tangan. "
        "Kuncilah ini pasti membuka ruangan penting. "
        "Kamu menemui dua pintu di persimpangan:"
    )
    time.sleep(0.3)
    tampilkan_teks_dramatis("- Pintu MERAH (terdengar suara tangisan)")
    time.sleep(0.2)
    tampilkan_teks_dramatis("- Pintu BIRU (sunyi senyap)")
    
    pilihan = tampilkan_pilihan(
        "Gunakan kunci pada pintu merah",
        "Gunakan kunci pada pintu biru"
    )
    
    if pilihan == '1':
        return cerita_pintu_merah_kunci(nyawa)
    else:
        return cerita_pintu_biru_kunci(nyawa)


def cerita_tidak_ambil_kunci(nyawa):
    """
    Cerita: Tidak mengambil kunci dari skeleton.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu memutuskan untuk tidak mengambil kunci. "
        "Kamu terus berjalan dengan hati-hati melewati skeleton tersebut."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nKamu menemukan ruangan dengan cermin besar. "
        "Tapi tiba-tiba... ada sosok hitam dalam cermin yang BUKANLAH bayanganmu! 👤"
    )
    time.sleep(0.3)
    
    # Event random
    hasil = gunakan_random_event(
        pesan_sukses="Sosok itu menatapmu dengan sedih dan menghilang. "
                     "Ternyata itu hantu pelindung istana. "
                     "Dia memberimu BATU BERHARGA yang bersinar (+15 nyawa)!",
        pesan_gagal="Sosok itu keluar dari cermin dan menyerangmu! 👤\n"
                    "Nyawa berkurang 20!",
        peluang_sukses=70
    )
    
    if hasil:
        nyawa = min(nyawa + 15, 100)
    else:
        nyawa -= 20
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nMeskipun tanpa kunci, kamu menemukan jalan lain. "
        "Ada dua tangga yang bisa kamu naiki ke lantai atas:"
    )
    time.sleep(0.3)
    
    pilihan = tampilkan_pilihan(
        "Tangga kiri yang bersinar putih",
        "Tangga kanan yang sangat gelap"
    )
    
    if pilihan == '1':
        return cerita_tangga_putih(nyawa)
    else:
        return cerita_tangga_gelap(nyawa)


def cerita_tombol_merah(nyawa):
    """
    Cerita: Menekan tombol merah.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu menekan tombol merah dengan penuh keberanian. "
        "Pintu besi terbuka dengan gemuruh!"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nNamun, api menyembur dari pintu! 🔥 BRUUAAAH!"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Kamu tersesat dari tangisan ini! Nyawa berkurang 20!"
    )
    nyawa -= 20
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nDi balik pintu api, kamu berangkat menuju ruangan bagus. "
        "Ternyata ini adalah kamar harta karun, penuh perhiasan!"
    )
    time.sleep(0.3)
    
    pilihan = tampilkan_pilihan(
        "Ambil harta karun dan pergi",
        "Abaikan harta, fokus menyelamatkan putri"
    )
    
    if pilihan == '1':
        return cerita_harta_karun_akhir(nyawa, is_greed=True)
    else:
        return cerita_lanjut_penyelamatan(nyawa)


def cerita_tombol_biru(nyawa):
    """
    Cerita: Menekan tombol biru.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu menekan tombol biru dengan perlahan. "
        "Pintu besi terbuka dengan mulus, tanpa bahaya!"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nKau lega telah membuat pilihan yang tepat. Pintu bersinar dengan cahaya biru tenang."
    )
    time.sleep(0.3)
    tampilkan_teks_dramatis(
        "\nKu pergi memasuki ruangan yang penuh dengan cermin mistis. "
        "Cermin-cermin tersebut menunjukan berbagai masa depan..."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nKu merasakan energi positif. Nyawa kembali normal! +10 nyawa bonus!"
    )
    nyawa = min(nyawa + 10, 100)
    
    tampilkan_status_nyawa(nyawa)
    
    tampilkan_teks_dramatis(
        "\nSetelah melewati ruangan cermin, kamu akhirnya tiba di balkon tinggi istana. "
        "Dari sini, kamu bisa melihat putri desa terikat di menara tertinggi!"
    )
    time.sleep(0.3)
    
    pilihan = tampilkan_pilihan(
        "Memanjat menara dengan tanganmu sendiri",
        "Mencari jembatan rahasia ke menara"
    )
    
    if pilihan == '1':
        return cerita_panjat_menara(nyawa)
    else:
        return cerita_jembatan_rahasia(nyawa)


def cerita_buka_pintu_langsung(nyawa):
    """
    Cerita: Membuka pintu emas langsung.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu menekan pegangan pintu emas. Pintu membuka perlahan..."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Cahaya keemasan memenuhi koridor. "
        "Tetapi... ini adalah jebakan! Perangkap jatuh menginjeksimu! 💥"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Kamu jatuh ke ruangan bawah. Nyawa berkurang 20!"
    )
    nyawa -= 20
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nTetapi, jatuhnya membawamu ke ruangan rahasia! "
        "Kamu melihat putri terikat di sini! Dia masih hidup!"
    )
    time.sleep(0.3)
    
    return cerita_putri_ditemukan(nyawa)


def cerita_cari_kunci_alternatif(nyawa):
    """
    Cerita: Mencari cara alternatif untuk memasuki ruangan.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu memilih untuk tidak langsung membuka pintu. "
        "Kamu menyelusuri dinding untuk mencari kunci atau mekanisme lainnya."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nBagus! Kamu menemukan panel tersembunyi dengan tiga tanda:"
    )
    time.sleep(0.3)
    tampilkan_teks_dramatis(
        "🌙 BULAN, ☀️ MATAHARI, ⭐ BINTANG"
    )
    time.sleep(0.3)
    
    pilihan = tampilkan_pilihan(
        "Tekan BULAN (simbol malam yang misterius)",
        "Tekan MATAHARI (simbol kehidupan)"
    )
    
    if pilihan == '1':
        tampilkan_teks_dramatis(
            "\nKamu tekan bulan. Tiba-tiba, pintu terbuka dengan lembut! "
            "Rupanya ini adalah pilihan yang tepat!"
        )
        time.sleep(0.3)
    else:
        tampilkan_teks_dramatis(
            "\nKamu tekan matahari. Alarm berbunyi! PIIIP PIIIP PIIIP! ⚠️"
        )
        time.sleep(0.3)
        tampilkan_teks_dramatis(
            "Perangkap menyerang. Nyawa berkurang 20!"
        )
        nyawa -= 20
        tampilkan_status_nyawa(nyawa)
        
        if nyawa <= 0:
            return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nKamu memasuki ruangan dan menemukan putri terikat!"
    )
    time.sleep(0.3)
    
    return cerita_putri_ditemukan(nyawa)


def cerita_tangga_putih(nyawa):
    """
    Cerita: Naik tangga putih yang bersinar.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu naik tangga putih yang penuh dengan cahaya lembut. "
        "Rasanya seperti sedang naik menuju surga."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nDi atas, kamu menemukan putri desa yang terikat di kursi! "
        "Tapi ada penyihir hitam yang menjaganya! 🧙‍♀️"
    )
    time.sleep(0.3)
    
    # Event random: adu sihir
    hasil = gunakan_random_event(
        pesan_sukses="Kamu melawan penyihir dengan kilat bijak! "
                     "Penyihir itu terpaksa melarikan diri!",
        pesan_gagal="Penyihir melontarkan mantra kegelapan! 🌑\n"
                    "Kamu terpukul mundur. Nyawa berkurang 20!",
        peluang_sukses=60
    )
    
    if not hasil:
        nyawa -= 20
        tampilkan_status_nyawa(nyawa)
        
        if nyawa <= 0:
            return nyawa, False
    
    tampilkan_teks_dramatis("\nAkhirnya, putri telah selamat!")
    time.sleep(0.3)
    
    return cerita_putri_selamat(nyawa, is_ending=True)


def cerita_tangga_gelap(nyawa):
    """
    Cerita: Naik tangga gelap.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu naik tangga gelap dengan tangan di tembok. "
        "Setiap langkah terdengar nyaring..."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nTiba-tiba, langkah berhenti. Tangga runtuh! KRAAASH! 💥"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Kamu jatuh ke ruangan di bawah. Nyawa berkurang 20!"
    )
    nyawa -= 20
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nNamun, jatuhnya membawamu ke ruangan rahasia tempat putri disimpan!"
    )
    time.sleep(0.3)
    
    return cerita_putri_ditemukan(nyawa)


def cerita_pintu_merah_kunci(nyawa):
    """
    Cerita: Menggunakan kunci pada pintu merah.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu memasukkan kunci emas ke lubang kunci pintu merah."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Pintu terbuka! Terdengar tangisan putri dengan jelas! 👧"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Kamu mendapati putri desa terikat di tepi jebakan lava!"
    )
    time.sleep(0.3)
    
    pilihan = tampilkan_pilihan(
        "Lompat melintasi jebakan untuk menjangkaunya",
        "Mencari jembatan atau tali di ruangan"
    )
    
    if pilihan == '1':
        # Event random: lompat
        hasil = gunakan_random_event(
            pesan_sukses="Kamu lompat dengan sempurna! Berhasil menjangkau putri!",
            pesan_gagal="Lompatan tidak sempurna! Kaki mu menyentuh lava! 🔥\n"
                        "Nyawa berkurang 20!",
            peluang_sukses=50
        )
        
        if not hasil:
            nyawa -= 20
            tampilkan_status_nyawa(nyawa)
            
            if nyawa <= 0:
                return nyawa, False
        
        tampilkan_teks_dramatis("\nKamu berhasil menyelamatkan putri!")
        return cerita_putri_selamat(nyawa, is_ending=True)
    else:
        tampilkan_teks_dramatis(
            "\nKamu menemukan jembatan penghubung! Putri terselamatkan dengan aman!"
        )
        time.sleep(0.3)
        
        return cerita_putri_selamat(nyawa, is_ending=True)


def cerita_pintu_biru_kunci(nyawa):
    """
    Cerita: Menggunakan kunci pada pintu biru.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu memasukkan kunci emas ke pintu biru. "
        "Pintu terbuka dan menampilkan ruangan kosong yang aneh."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Tapi ini hanyalah pintu jebakan! Kamu terjebak dalam ilusi! 🌀"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Nyawa berkurang 20 karena pertarungan mental dengan ilusi!"
    )
    nyawa -= 20
    
    tampilkan_status_nyawa(nyawa)
    
    if nyawa <= 0:
        return nyawa, False
    
    tampilkan_teks_dramatis(
        "\nSetelah melepaskan diri dari ilusi, kamu menemukan pintu tersembunyi lainnya. "
        "Akhirnya, kamu temukan putri di sana!"
    )
    time.sleep(0.3)
    
    return cerita_putri_pada_akhirnya(nyawa)


def cerita_panjat_menara(nyawa):
    """
    Cerita: Memanjat menara.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu mulai memanjat menara dengan tangan dan kaki. "
        "Tinggi sekali! Badanmu gemetar..."
    )
    time.sleep(0.3)
    
    # Event random: berhasil atau jatuh
    hasil = gunakan_random_event(
        pesan_sukses="Dengan usaha keras, kamu berhasil mencapai puncak menara! "
                     "Putri melihatmu dan menangis senang!",
        pesan_gagal="Pertengahan perjalanan, tangan mu tergelincir! 😱\n"
                    "Kamu hampir jatuh tetapi berhasil menahan diri. Nyawa berkurang 20!",
        peluang_sukses=55
    )
    
    if not hasil:
        nyawa -= 20
        tampilkan_status_nyawa(nyawa)
        
        if nyawa <= 0:
            return nyawa, False
    
    tampilkan_teks_dramatis("\nAkhirnya, putri terselamatkan!")
    time.sleep(0.3)
    
    return cerita_putri_selamat(nyawa, is_ending=True)


def cerita_jembatan_rahasia(nyawa):
    """
    Cerita: Mencari jembatan rahasia.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu mencari jembatan rahasia di sekitar balkon. "
        "Akhirnya kamu temukan!"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Jembatan terbuat dari cahaya bendi yang aneh tetapi kokoh. "
        "Kamu berjalan dengan percaya diri melintasinya."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Sampai di menara, kamu menemukan putri dalam kondisi aman! "
        "Putri sangat senang melihatmu!"
    )
    time.sleep(0.3)
    
    nyawa = min(nyawa + 5, 100)  # Bonus kecil karena perjalanan aman
    tampilkan_status_nyawa(nyawa)
    
    return cerita_putri_selamat(nyawa, is_ending=True)


def cerita_putri_ditemukan(nyawa):
    """
    Cerita: Putri ditemukan di ruangan rahasia.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nPutri melihatmu dan matanya membulat. "
        "'Penyelamatku! Berkat pada dewa-dewa!'"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nNamun, tiba-tiba, dinding bergetar! "
        "Istana ini sedang runtuh! 💥 Kalian mesti segera keluar!"
    )
    time.sleep(0.3)
    
    pilihan = tampilkan_pilihan(
        "Lari menuju pintu utama dengan buruan",
        "Mencari jalan sembunyian khusus"
    )
    
    if pilihan == '1':
        tampilkan_teks_dramatis(
            "\nKamu dan putri berlari dengan cepat! Batu-batu jatuh di sekitar kalian! "
            "Tetapi kalian berhasil keluar sebelum istana full runtuh!"
        )
        time.sleep(0.3)
    else:
        tampilkan_teks_dramatis(
            "\nKamu menemukan terowongan rahasia! Kalian berjalan melaluinya dengan aman."
        )
        time.sleep(0.3)
    
    return cerita_putri_selamat(nyawa, is_ending=True)


def cerita_putri_selamat(nyawa, is_ending=False):
    """
    Cerita: Putri telah selamat.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\n" + "="*60
    )
    
    tampilkan_teks_dramatis(
        "\n🎉 PUTRI TELAH TERSELAMATKAN! 🎉"
    )
    
    tampilkan_teks_dramatis(
        "\nKamu dan putri kembali ke desa dengan selamat. "
        "Penduduk desa bersorak gembira melihat putri mereka kembali!"
    )
    time.sleep(0.5)
    
    tampilkan_teks_dramatis(
        "\nPenduduk desa memberikan hadiah besar - harta karun yang mereka janjikan! "
        "Kamu menjadi PAHLAWAN LEGENDARIS! 👑"
    )
    time.sleep(0.5)
    
    tampilkan_teks_dramatis("\n" + "="*60)
    
    return nyawa, True


def cerita_putri_pada_akhirnya(nyawa):
    """
    Cerita: Putri ditemukan pada akhirnya.
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nDalam pencarian panjang itu, akhirnya... kamu menemukan putri! "
        "Dia masih aman, meski terjebak lama."
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "\nKalian berhasil melarikan diri dan istana runtuh di belakang kalian!"
    )
    time.sleep(0.3)
    
    return cerita_putri_selamat(nyawa, is_ending=True)


def cerita_harta_karun_akhir(nyawa, is_greed=False):
    """
    Cerita: Mengambil harta karun (rute serakah).
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\n" + "="*60
    )
    
    if is_greed:
        tampilkan_teks_dramatis(
            "\n⚠️  AKHIR ALTERNATIF: KERAKUSAN ⚠️"
        )
        
        tampilkan_teks_dramatis(
            "\nKamu mengisi tas dengan harta karun dan lupa tentang putri. "
            "Saat kamu ingin pergi, pintu terkunci!"
        )
        time.sleep(0.3)
        
        tampilkan_teks_dramatis(
            "Istana runtuh karena kutukan! Kamu terjebak di bawah puing-puing! 💀"
        )
        time.sleep(0.3)
        
        tampilkan_teks_dramatis(
            "AKHIR YANG TRAGIS... Kerakusan adalah akar dari kematian mu."
        )
        time.sleep(0.3)
        
        tampilkan_teks_dramatis("\n" + "="*60)
        
        return 0, False  # Game Over
    else:
        return cerita_putri_selamat(nyawa, is_ending=True)


def cerita_lanjut_penyelamatan(nyawa):
    """
    Cerita: Lanjut menyelamatkan putri (mengabaikan harta).
    
    Returns:
        tuple: (nyawa_baru, status_lanjut)
    """
    tampilkan_teks_dramatis(
        "\nKamu membiarkan harta karun itu dan fokus pada misi penyelamatan. "
        "Keputusan yang mulia!"
    )
    time.sleep(0.3)
    
    tampilkan_teks_dramatis(
        "Kamu terus menjelajahi istana dan akhirnya menemukan putri!"
    )
    time.sleep(0.3)
    
    return cerita_putri_selamat(nyawa, is_ending=True)


# ============================================================================
# LAYAR AKHIR GAME
# ============================================================================

def layar_menang():
    """Menampilkan layar kemenangan dengan ASCII art."""
    print(WIN_ART)
    tampilkan_teks_dramatis("\n🏆 SELAMAT! KAMU TELAH MENYELESAIKAN PETUALANGAN! 🏆")
    tampilkan_teks_dramatis("\nKamu adalah seorang PAHLAWAN sejati dan akan diingat selamanya!\n")


def layar_kalah():
    """Menampilkan layar kekalahan dengan ASCII art."""
    print(LOSE_ART)
    tampilkan_teks_dramatis("\n💀 SAYANG... PETUALANGANMU BERAKHIR TRAGIS 💀")
    tampilkan_teks_dramatis("\nNyawamu habis. Mungkin kau perlu strategi yang berbeda.\n")


# ============================================================================
# LOOP GAME UTAMA
# ============================================================================

def jalankan_game():
    """
    Menjalankan loop utama game.
    Pemain dapat bermain berkali-kali.
    """
    print("\n")
    tampilkan_teks_dramatis("╔" + "═"*58 + "╗")
    tampilkan_teks_dramatis("║" + " "*58 + "║")
    tampilkan_teks_dramatis("║" + "  🎮 SELAMAT DATANG DI GAME PETUALANGAN RAHASIA 🎮  " + "║")
    tampilkan_teks_dramatis("║" + " "*58 + "║")
    tampilkan_teks_dramatis("╚" + "═"*58 + "╝")
    time.sleep(0.5)
    
    bermain_lagi = True
    
    while bermain_lagi:
        # Inisialisasi nyawa
        nyawa = 100
        
        # Mulai cerita
        nyawa, menang = cerita_awal(nyawa)
        
        # Main loop cerita
        while nyawa > 0 and not menang:
            time.sleep(0.5)
        
        # Tampilkan akhir game
        if menang:
            layar_menang()
        else:
            layar_kalah()
        
        # Tanyakan apakah ingin bermain lagi
        while True:
            replay = input("\n🎮 Ingin bermain lagi? (y/n): ").strip().lower()
            if replay in ['y', 'n']:
                bermain_lagi = (replay == 'y')
                break
            print("❌ Masukan tidak valid! Ketik 'y' atau 'n'.")
        
        if bermain_lagi:
            tampilkan_teks_dramatis("\n" + "="*60)
            tampilkan_teks_dramatis("📖 MEMULAI PETUALANGAN BARU...\n")
            tampilkan_teks_dramatis("="*60)
            time.sleep(1)
    
    tampilkan_teks_dramatis("\n" + "="*60)
    tampilkan_teks_dramatis("Terima kasih telah bermain! Sampai jumpa, petualang! 👋")
    tampilkan_teks_dramatis("="*60 + "\n")


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    jalankan_game()