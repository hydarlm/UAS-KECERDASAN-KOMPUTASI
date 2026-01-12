## 🚀 Cara Menggunakan

### 1. Clone Repository

```bash
git clone https://github.com/username/UAS-KECERDASAN-KOMPUTASI.git
cd UAS-KECERDASAN-KOMPUTASI
```

### 2. Install Dependencies

```bash
pip install pandas
```

**Requirements:**
- Python 3.7+
- pandas
- math (built-in)
- collections (built-in)

### 3. Jalankan Program

```bash
python DecisionTree.py
```

## 📊 Output Program

Program akan menampilkan:

1. **Info Dataset**: Jumlah data dan distribusi kelas
2. **Entropy Total**: Nilai ketidakpastian dataset
3. **Information Gain**: Nilai IG untuk setiap atribut dengan breakdown detail
4. **Kesimpulan**: Ranking atribut dan rekomendasi root node

### Contoh Output:

```
======================================================================
🎓 LAPORAN ANALISIS DECISION TREE MENGGUNAKAN ALGORITMA ID3 🎓
======================================================================

📊 INFO DATASET:
   Total data yang dipakai: 20 baris
   Atribut input: Weather, Temperature, Wind
   Target/Label: Play

📈 DISTRIBUSI KELAS TARGET:
   No :  9 data ( 45.0%) █████████
   Yes: 11 data ( 55.0%) ███████████

======================================================================
📐 LANGKAH 1: HITUNG ENTROPY TOTAL (S)
======================================================================
   Entropy(S) = 0.9928

   💡 Penjelasan:
   - Entropy itu kayak ngukur seberapa 'berantakan' data kita
   - Kalau entropy = 0, berarti data udah perfect (semua sama)
   - Kalau entropy tinggi, berarti datanya masih campur aduk
   - Entropy kita: 0.9928 → masih campur antara Yes & No

======================================================================
🔍 LANGKAH 2: HITUNG INFORMATION GAIN TIAP ATRIBUT
======================================================================
   (Cari atribut mana yang paling jago buat misahin data!)

   1. Atribut: Weather
      Information Gain = 0.4857
      Breakdown per nilai:
         • Cloudy  :  7 data → Yes:  7, No:  0 ✅ (dominan Yes)
         • Rainy   :  6 data → Yes:  3, No:  3 ⚖️  (seimbang)
         • Sunny   :  7 data → Yes:  1, No:  6 ❌ (dominan No)

   2. Atribut: Temperature
      Information Gain = 0.1223
      Breakdown per nilai:
         • High    :  6 data → Yes:  2, No:  4 ❌ (dominan No)
         • Low     :  6 data → Yes:  5, No:  1 ✅ (dominan Yes)
         • Medium  :  8 data → Yes:  4, No:  4 ⚖️  (seimbang)

   3. Atribut: Wind
      Information Gain = 0.1146
      Breakdown per nilai:
         • Strong  :  9 data → Yes:  3, No:  6 ❌ (dominan No)
         • Weak    : 11 data → Yes:  8, No:  3 ✅ (dominan Yes)

======================================================================
🏆 KESIMPULAN:
======================================================================

   Ranking Information Gain:
   🥇 #1. Weather     : 0.4857
   🥈 #2. Temperature : 0.1223
   🥉 #3. Wind        : 0.1146

   ✨ ATRIBUT TERPILIH SEBAGAI ROOT NODE: Weather
   💪 Information Gain tertinggi: 0.4857

   📝 Catatan:
   - Weather dipilih karena punya IG paling gede
   - Artinya Weather paling jago buat misahin data Yes/No
   - Di decision tree, ini bakal jadi node paling atas (root)

======================================================================
```

## 🧮 Rumus yang Digunakan

### Entropy
```
Entropy(S) = -Σ p(i) * log₂(p(i))
```
Dimana:
- S = dataset
- p(i) = proporsi kelas i dalam dataset

### Information Gain
```
IG(S, A) = Entropy(S) - Σ (|Sᵥ|/|S|) * Entropy(Sᵥ)
```
Dimana:
- S = dataset parent
- A = atribut
- Sᵥ = subset untuk nilai v dari atribut A
- |S| = jumlah data dalam S
