import math
from collections import Counter
import pandas as pd

# ========================================
# BAGIAN 1: DATASET
# ========================================
# Dataset berisi data pelatihan untuk decision tree
# Format: [Weather, Temperature, Wind, Play]
# Play adalah target/label yang ingin diprediksi (Yes/No)
data = [
    ["Sunny", "High", "Strong", "No"],
    ["Sunny", "High", "Weak", "No"],
    ["Cloudy", "High", "Strong", "Yes"],
    ["Rainy", "Medium", "Strong", "No"],
    ["Rainy", "Low", "Weak", "Yes"],
    ["Rainy", "Low", "Weak", "Yes"],
    ["Cloudy", "Low", "Weak", "Yes"],
    ["Sunny", "Medium", "Strong", "No"],
    ["Sunny", "Low", "Weak", "Yes"],
    ["Rainy", "Medium", "Weak", "Yes"],
    ["Sunny", "Medium", "Weak", "No"],
    ["Cloudy", "Medium", "Strong", "Yes"],
    ["Cloudy", "High", "Weak", "Yes"],
    ["Rainy", "High", "Strong", "No"],
    ["Cloudy", "Medium", "Weak", "Yes"],
    ["Sunny", "Medium", "Strong", "No"],
    ["Rainy", "Low", "Strong", "No"],
    ["Cloudy", "Low", "Strong", "Yes"],
    ["Sunny", "High", "Weak", "No"],
    ["Cloudy", "Medium", "Weak", "Yes"]
]

# Konversi data list menjadi DataFrame untuk memudahkan manipulasi
df = pd.DataFrame(data, columns=["Weather", "Temperature", "Wind", "Play"])


# ========================================
# BAGIAN 2: FUNGSI ENTROPY
# ========================================
def calculate_entropy(target_column):
    """
    Menghitung entropy dari kolom target.
    
    Entropy mengukur tingkat ketidakpastian/kekacauan dalam data.
    Rumus: Entropy = -Σ(p * log2(p))
    
    Parameter:
    - target_column: kolom yang berisi label (Yes/No)
    
    Return:
    - nilai entropy (float)
    
    Contoh:
    - Jika semua data sama (semua Yes atau semua No), entropy = 0 (tidak ada ketidakpastian)
    - Jika data terbagi rata 50-50, entropy maksimal
    """
    # Hitung total jumlah data
    total_samples = len(target_column)
    
    # Hitung frekuensi kemunculan setiap nilai (Yes, No)
    value_counts = Counter(target_column)
    
    # Inisialisasi entropy
    entropy_value = 0
    
    # Hitung entropy untuk setiap nilai unik
    for count in value_counts.values():
        # Hitung probabilitas (p = jumlah nilai / total data)
        probability = count / total_samples
        
        # Tambahkan ke entropy: -p * log2(p)
        entropy_value -= probability * math.log2(probability)
    
    return entropy_value


# ========================================
# BAGIAN 3: FUNGSI INFORMATION GAIN
# ========================================
def calculate_information_gain(dataframe, attribute_name):
    """
    Menghitung Information Gain untuk sebuah atribut.
    
    Information Gain mengukur seberapa baik sebuah atribut memisahkan data.
    Rumus: IG = Entropy(parent) - Σ(weighted Entropy(children))
    
    Parameter:
    - dataframe: DataFrame yang berisi data
    - attribute_name: nama atribut yang akan dihitung (Weather/Temperature/Wind)
    
    Return:
    - nilai information gain (float)
    
    Semakin tinggi IG, semakin baik atribut tersebut untuk memisahkan data.
    """
    # LANGKAH 1: Hitung entropy dari parent (sebelum split)
    parent_entropy = calculate_entropy(dataframe["Play"])
    
    # LANGKAH 2: Ambil semua nilai unik dari atribut
    unique_values = dataframe[attribute_name].unique()
    
    # LANGKAH 3: Hitung weighted entropy dari children (setelah split)
    weighted_entropy = 0
    
    for value in unique_values:
        # Filter data berdasarkan nilai atribut
        subset = dataframe[dataframe[attribute_name] == value]
        
        # Hitung bobot (proporsi subset terhadap total data)
        weight = len(subset) / len(dataframe)
        
        # Hitung entropy subset
        subset_entropy = calculate_entropy(subset["Play"])
        
        # Tambahkan weighted entropy
        weighted_entropy += weight * subset_entropy
    
    # LANGKAH 4: Hitung Information Gain
    # IG = Entropy(parent) - Weighted Entropy(children)
    information_gain = parent_entropy - weighted_entropy
    
    return information_gain


# ========================================
# BAGIAN 4: ANALISIS DAN OUTPUT
# ========================================
def analyze_decision_tree():
    """
    Fungsi utama untuk menganalisis dataset dan menampilkan hasil.
    """
    print("\n" + "="*70)
    print("🎓 LAPORAN ANALISIS DECISION TREE MENGGUNAKAN ALGORITMA ID3 🎓")
    print("="*70)
    
    # Tampilkan informasi dataset
    print(f"\n📊 INFO DATASET:")
    print(f"   Total data yang dipakai: {len(df)} baris")
    print(f"   Atribut input: {', '.join(df.columns[:-1])}")
    print(f"   Target/Label: {df.columns[-1]}")
    
    # Hitung dan tampilkan distribusi target
    target_distribution = Counter(df["Play"])
    print(f"\n📈 DISTRIBUSI KELAS TARGET:")
    for label, count in target_distribution.items():
        percentage = count/len(df)*100
        bar = "█" * int(percentage/5)
        print(f"   {label:3s}: {count:2d} data ({percentage:5.1f}%) {bar}")
    
    # Hitung entropy total
    total_entropy = calculate_entropy(df["Play"])
    print(f"\n{'='*70}")
    print(f"📐 LANGKAH 1: HITUNG ENTROPY TOTAL (S)")
    print(f"{'='*70}")
    print(f"   Entropy(S) = {total_entropy:.4f}")
    print(f"\n   💡 Penjelasan:")
    print(f"   - Entropy itu kayak ngukur seberapa 'berantakan' data kita")
    print(f"   - Kalau entropy = 0, berarti data udah perfect (semua sama)")
    print(f"   - Kalau entropy tinggi, berarti datanya masih campur aduk")
    print(f"   - Entropy kita: {total_entropy:.4f} → masih campur antara Yes & No")
    
    # Hitung information gain untuk setiap atribut
    print(f"\n{'='*70}")
    print(f"🔍 LANGKAH 2: HITUNG INFORMATION GAIN TIAP ATRIBUT")
    print(f"{'='*70}")
    print(f"   (Cari atribut mana yang paling jago buat misahin data!)")
    
    attributes = ["Weather", "Temperature", "Wind"]
    gains = {}
    
    for i, attr in enumerate(attributes, 1):
        gain = calculate_information_gain(df, attr)
        gains[attr] = gain
        
        print(f"\n   {i}. Atribut: {attr}")
        print(f"      Information Gain = {gain:.4f}")
        print(f"      Breakdown per nilai:")
        
        for value in sorted(df[attr].unique()):
            subset = df[df[attr] == value]
            target_dist = Counter(subset["Play"])
            yes_count = target_dist.get('Yes', 0)
            no_count = target_dist.get('No', 0)
            
            print(f"         • {value:8s}: {len(subset):2d} data ", end="")
            print(f"→ Yes: {yes_count:2d}, No: {no_count:2d}", end="")
            
            # Tambahkan emoji indikator
            if yes_count > no_count:
                print(" ✅ (dominan Yes)")
            elif no_count > yes_count:
                print(" ❌ (dominan No)")
            else:
                print(" ⚖️  (seimbang)")
    
    # Tentukan atribut terbaik
    best_attribute = max(gains, key=gains.get)
    sorted_gains = sorted(gains.items(), key=lambda x: x[1], reverse=True)
    
    print(f"\n{'='*70}")
    print(f"🏆 KESIMPULAN:")
    print(f"{'='*70}")
    print(f"\n   Ranking Information Gain:")
    for rank, (attr, gain) in enumerate(sorted_gains, 1):
        medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉"
        print(f"   {medal} #{rank}. {attr:12s}: {gain:.4f}")
    
    print(f"\n   ✨ ATRIBUT TERPILIH SEBAGAI ROOT NODE: {best_attribute}")
    print(f"   💪 Information Gain tertinggi: {gains[best_attribute]:.4f}")
    print(f"\n   📝 Catatan:")
    print(f"   - {best_attribute} dipilih karena punya IG paling gede")
    print(f"   - Artinya {best_attribute} paling jago buat misahin data Yes/No")
    print(f"   - Di decision tree, ini bakal jadi node paling atas (root)")
    print(f"\n" + "="*70)


# ========================================
# BAGIAN 5: EKSEKUSI PROGRAM
# ========================================
if __name__ == "__main__":
    analyze_decision_tree()