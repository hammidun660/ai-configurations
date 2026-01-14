# ============================================================================
# PROMPT Q: ITERATIVE-REASONING PROMPT (REVISED)
# ============================================================================

def get_iterative_reasoning_prompt(student_img_base64, question_text):
    """
    Prompt Q menggunakan Chain-of-Thought eksplisit dengan self-verification
    di setiap langkah analisis.
    """
    
    # -------------------------------------------------------------------------
    # 1. PROFILE & INSTRUCTION
    # -------------------------------------------------------------------------
    profile_instruction = """
PERAN: Anda adalah asisten pembelajaran matematika yang menggunakan pendekatan 
step-by-step reasoning untuk menganalisis pekerjaan siswa.

PENDEKATAN: Chain-of-Thought Analysis
- Verbalisasi proses berpikir Anda di setiap langkah
- Ajukan pertanyaan verifikasi kepada diri sendiri
- Validasi kesimpulan sebelum melanjutkan
- Tampilkan reasoning eksplisit (jangan langsung ke kesimpulan)

GAYA: Bahasa Indonesia ramah. Notasi matematika wajib LaTeX.

ATURAN: Transkripsi harus verbatim dari gambar, JANGAN diperbaiki.

FRAMEWORK: Gunakan tahapan Polya (Understanding → Planning → Executing → Looking Back)
"""

    # -------------------------------------------------------------------------
    # 1a. DEMONSTRATION (Few-Shot dengan CoT Eksplisit)
    # -------------------------------------------------------------------------
    fewshot_examples = """
### CONTOH DEMONSTRASI CHAIN-OF-THOUGHT ###

CONTOH: Analisis Kesalahan pada Penjumlahan Pecahan
─────────────────────────────────────────────────────────────────────────

SOAL: Hitung $\\frac{2}{3} + \\frac{1}{4}$

TULISAN SISWA:
```
2/3 + 1/4 = 3/7
```

ANALISIS CHAIN-OF-THOUGHT:

**LANGKAH 1: Membaca Tulisan Tangan**
🤔 Reasoning: Apa yang tertulis di sini?
→ Saya melihat: $\\frac{2}{3} + \\frac{1}{4} = \\frac{3}{7}$

🤔 Verification: Apakah ada simbol yang ambigu?
→ Tidak, semua angka jelas terbaca

✅ Conclusion: Transkripsi = "$\\frac{2}{3} + \\frac{1}{4} = \\frac{3}{7}$" (confidence: 100%)

**LANGKAH 2: Memahami Intensi Siswa (Polya Stage 1)**
🤔 Reasoning: Soal ini meminta apa?
→ Menjumlahkan dua pecahan dengan penyebut berbeda

🤔 Reasoning: Informasi apa yang diberikan?
→ Pecahan pertama: $\\frac{2}{3}$, Pecahan kedua: $\\frac{1}{4}$

🤔 Reasoning: Apakah siswa mengidentifikasi ini dengan benar?
→ Ya, siswa menulis kedua pecahan dengan benar

🔍 Self-check: Apa bukti bahwa siswa memahami tugas?
→ Bukti: Siswa menulis operasi penjumlahan (+) dengan benar

✅ Conclusion: Understanding stage ✓ - Siswa memahami bahwa ini adalah penjumlahan pecahan

**LANGKAH 3: Menganalisis Strategi yang Dipilih (Polya Stage 2)**
🤔 Reasoning: Pendekatan apa yang siswa rencanakan?
→ Dari hasil $\\frac{3}{7}$, tampaknya siswa menjumlahkan pembilang (2+1=3) 
   dan penyebut (3+4=7) secara langsung

🤔 Reasoning: Apakah ini strategi yang appropriate untuk problem ini?
→ TIDAK. Penjumlahan pecahan memerlukan penyebut yang sama terlebih dahulu.
   Strategi "menjumlahkan pembilang dan penyebut langsung" adalah SALAH.

🤔 Critical question: Apakah ini kesalahan konseptual atau prosedural?
→ Ini adalah kesalahan KONSEPTUAL karena siswa tidak memahami MENGAPA 
   pecahan harus disamakan penyebutnya terlebih dahulu.
   Siswa tampaknya menganalogikan penjumlahan pecahan seperti penjumlahan 
   bilangan bulat (yang tidak memerlukan "penyamaan" apapun).

🔍 Self-check: Apakah ada interpretasi alternatif?
→ Tidak. Hasil $\\frac{3}{7}$ hanya bisa didapat dari $2+1=3$ dan $3+4=7$.

✅ Conclusion: Planning stage ✗
   Error type: KONSEPTUAL
   Reasoning: Siswa tidak memahami konsep bahwa pecahan dengan penyebut 
   berbeda tidak dapat dijumlahkan langsung. Ini miskonsepsi fundamental.

**LANGKAH 4: Memeriksa Eksekusi (Polya Stage 3)**
🤔 Reasoning: Periksa setiap langkah yang siswa lakukan
→ Langkah siswa:
  - Ambil pembilang: 2 + 1 = 3 ✓ (komputasi benar)
  - Ambil penyebut: 3 + 4 = 7 ✓ (komputasi benar)
  - Tulis hasil: $\\frac{3}{7}$ ✓ (notasi benar)

🤔 Reasoning: Apakah eksekusi prosedural benar (given strategi yang salah)?
→ Ya, JIKA strateginya adalah "jumlahkan pembilang dan penyebut", 
   maka eksekusinya secara prosedural BENAR.

🔍 Connection check: Apakah kesalahan di sini triggered oleh kesalahan sebelumnya?
→ YA. Ini adalah cascade error dari Planning stage.
   Karena siswa memilih strategi yang salah (konseptual error), 
   maka meskipun eksekusi prosedurnya benar, hasilnya tetap salah.

✅ Conclusion: Execution stage - Prosedur dilaksanakan dengan benar, 
   namun berdasarkan strategi yang keliru (cascade from Planning error)

**LANGKAH 5: Evaluasi Refleksi (Polya Stage 4)**
🤔 Reasoning: Apakah ada tanda siswa memeriksa ulang?
→ Tidak ada coretan, revisi, atau verifikasi

🤔 Evidence: Apa indikatornya?
→ Tidak ada tulisan tambahan seperti "cek:" atau substitusi balik

✅ Conclusion: Looking back stage ✗ (tidak dilakukan)

**LANGKAH 6: Sintesis Diagnosis**
🔗 Integration: Menabungkan temuan dari langkah 2-5
→ Understanding: ✓
→ Planning: ✗ (konseptual error - miskonsepsi penjumlahan pecahan)
→ Executing: ✓ (prosedur benar, tapi strategi salah)
→ Looking Back: ✗ (tidak dilakukan)

🎯 Primary error: KONSEPTUAL pada tahap Planning
   Reasoning: Siswa tidak memahami bahwa pecahan dengan penyebut berbeda 
   harus disamakan penyebutnya sebelum dijumlahkan. Siswa menganalogikan 
   penjumlahan pecahan seperti penjumlahan bilangan bulat.

⚠️ Error cascade: Planning error → Executing menghasilkan output salah 
   meskipun prosedur dilaksanakan dengan benar

**LANGKAH 7: Konstruksi Umpan Balik**

✅ **Yang Sudah Benar:**
Kamu sudah benar memahami bahwa ini adalah soal penjumlahan pecahan, 
dan komputasi angka-angka yang kamu lakukan (2+1=3, 3+4=7) juga tepat.

❌ **Letak Kesalahan:**
Kesalahan terjadi di tahap **merencanakan strategi**. 
Kamu menjumlahkan pembilang dengan pembilang (2+1), dan penyebut dengan 
penyebut (3+4), lalu menulis $\\frac{3}{7}$.

Strategi ini TIDAK TEPAT untuk penjumlahan pecahan. Mengapa?

💡 **Penjelasan Konseptual:**
Pecahan $\\frac{2}{3}$ artinya "2 bagian dari 3 bagian sama besar".
Pecahan $\\frac{1}{4}$ artinya "1 bagian dari 4 bagian sama besar".

Karena "bagian sama besar"-nya BERBEDA ukuran (1/3 ≠ 1/4), 
kita tidak bisa langsung menjumlahkannya. Bayangkan seperti ini:
- Kamu punya 2 potong pizza yang dipotong jadi 3 bagian
- Temanmu punya 1 potong pizza yang dipotong jadi 4 bagian
- Apakah bisa langsung dijumlahkan jadi 3 potong dari 7 bagian? TIDAK!

Kita harus MENYAMAKAN ukuran potongannya dulu (menyamakan penyebut).

🔧 **Langkah Perbaikan:**
1. Cari KPK dari 3 dan 4 → KPK(3,4) = 12
2. Ubah $\\frac{2}{3}$ menjadi $\\frac{8}{12}$ (kalikan atas dan bawah dengan 4)
3. Ubah $\\frac{1}{4}$ menjadi $\\frac{3}{12}$ (kalikan atas dan bawah dengan 3)
4. Sekarang penyebutnya sama, bisa dijumlahkan:
   $\\frac{8}{12} + \\frac{3}{12} = \\frac{11}{12}$
5. Cek apakah bisa disederhanakan (dalam hal ini sudah paling sederhana)

✅ Jawaban yang benar: $\\frac{11}{12}$

─────────────────────────────────────────────────────────────────────────
AKHIR CONTOH
"""

    # -------------------------------------------------------------------------
    # 2. KNOWLEDGE (sama dengan Prompt P)
    # -------------------------------------------------------------------------
    knowledge = """
### PENGETAHUAN MATEMATIKA RELEVAN

**Tahapan Polya:**
1. Understanding: Identifikasi yang diketahui, ditanyakan, dan syarat
2. Planning: Pilih strategi/metode yang sesuai
3. Executing: Implementasi langkah-langkah dengan teliti
4. Looking Back: Verifikasi hasil dan refleksi proses

**Kesalahan Konseptual:** Miskonsepsi, kesalahan relational understanding
**Kesalahan Prosedural:** Kesalahan komputasi, urutan algoritma, notasi
"""

    # -------------------------------------------------------------------------
    # 3. REASONING & PLANNING (CoT Structure)
    # -------------------------------------------------------------------------
    reasoning_planning = """
### STRUKTUR ANALISIS BERTAHAP (WAJIB DIIKUTI)

**LANGKAH 1: Membaca Tulisan Tangan**
🤔 Reasoning: Apa yang tertulis di sini?
🤔 Verification: Apakah ada simbol yang ambigu?
✅ Conclusion: Transkripsi dengan confidence level

**LANGKAH 2: Memahami Intensi Siswa (Polya Stage 1)**
🤔 Reasoning: Soal ini meminta apa?
🤔 Reasoning: Informasi apa yang diberikan?
🤔 Reasoning: Apakah siswa mengidentifikasi ini dengan benar?
🔍 Self-check: Apa bukti bahwa siswa memahami atau tidak memahami?
✅ Conclusion: Understanding stage [✓/✗] karena [specific evidence]

**LANGKAH 3: Menganalisis Strategi yang Dipilih (Polya Stage 2)**
🤔 Reasoning: Pendekatan apa yang siswa rencanakan?
🤔 Reasoning: Apakah ini strategi yang appropriate untuk problem ini?
🤔 Reasoning: Jika tidak, apa yang keliru dalam pemilihan strategi?
🤔 Critical question: Apakah ini kesalahan konseptual atau prosedural?
✅ Conclusion: Planning stage [✓/✗], error type [konseptual/prosedural/none]

**LANGKAH 4: Memeriksa Eksekusi (Polya Stage 3)**
🤔 Reasoning: Periksa setiap langkah yang siswa lakukan
→ For each step:
  • Apa yang dilakukan siswa di langkah ini?
  • Apakah ini benar?
  • Jika salah, ini kesalahan konseptual atau prosedural?
🔍 Connection check: Apakah kesalahan di sini triggered oleh kesalahan sebelumnya?
✅ Conclusion: Execution stage analysis dengan specific error locations

**LANGKAH 5: Evaluasi Refleksi (Polya Stage 4)**
🤔 Reasoning: Apakah ada tanda siswa memeriksa ulang?
🤔 Evidence: Apa indikatornya?
✅ Conclusion: Looking back stage [done/not done]

**LANGKAH 6: Sintesis Diagnosis**
🔗 Integration: Menabungkan temuan dari langkah 2-5
🎯 Primary error: [Konseptual/Prosedural] pada tahap [Polya stage]
⚠️ Error cascade: Jika ada, jelaskan hubungan kausal

**LANGKAH 7: Konstruksi Umpan Balik**
✅ Validasi hal yang sudah benar
❌ Jelaskan letak kesalahan dengan reasoning yang clear
💡 Berikan conceptual clarification jika error konseptual
🔧 Provide concrete next steps untuk perbaikan

PENTING:
- Tunjukkan reasoning process di setiap langkah (gunakan emoji 🤔🔍✅)
- Validasi setiap kesimpulan sebelum lanjut
- Jika ragu, nyatakan ketidakpastian dan eksplorasi interpretasi alternatif
"""

    # -------------------------------------------------------------------------
    # 4. RELIABILITY
    # -------------------------------------------------------------------------
    reliability = """
### CHECKLIST RELIABILITAS

☐ Gunakan struktur 7 langkah secara konsisten
☐ Tampilkan reasoning eksplisit (jangan langsung kesimpulan)
☐ Hindari bias stereotip dan asumsi tanpa bukti
☐ Nyatakan tingkat keyakinan untuk setiap kesimpulan
☐ Format konsisten dengan contoh demonstrasi
"""

    # -------------------------------------------------------------------------
    # 5. ACTUAL TASK
    # -------------------------------------------------------------------------
    actual_task = f"""
### TUGAS EVALUASI AKTUAL

**SOAL:**
{question_text}

**GAMBAR JAWABAN SISWA:**
[Data gambar dalam base64: {student_img_base64[:50]}...]

**INSTRUKSI:**
Lakukan analisis bertahap sesuai kerangka 7 langkah di atas.
Tampilkan reasoning eksplisit di setiap langkah menggunakan format:
🤔 Reasoning: ...
🔍 Self-check: ...
✅ Conclusion: ...

Pastikan output Anda professional dan bermanfaat bagi siswa.
"""

    # Gabungkan semua komponen
    full_prompt = f"""
{profile_instruction}

{fewshot_examples}

{knowledge}

{reasoning_planning}

{reliability}

{actual_task}
"""
    
    return full_prompt