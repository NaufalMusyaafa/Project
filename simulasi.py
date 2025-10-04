import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- TAHAP 1: KONFIGURASI SIMULASI ---

# Daftar 12 state sesuai yang telah kita tentukan
STATES = [
    'Pintu Masuk', 'Pusat Informasi', 'Loket Kereta', 'Loket Bus', 
    'Area Komersial', 'R. Tunggu Kereta', 'R. Tunggu Bus', 
    'Toilet dkt. Loket', 'Toilet dkt. R. Tunggu', 'Peron Kereta', 
    'Halte Bus', 'Pintu Keluar'
]

# Matriks Transisi 12x12 (dalam bentuk desimal)
TRANSITION_MATRIX = np.array([
    # PM   PI    LKK   LKB   AK    RTK   RTB   TL    TRT   PK    HB    PKL
    [0.00, 0.10, 0.40, 0.25, 0.10, 0.05, 0.05, 0.05, 0.00, 0.00, 0.00, 0.00], # Dari Pintu Masuk
    [0.00, 0.00, 0.45, 0.45, 0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.05], # Dari Pusat Informasi
    [0.00, 0.00, 0.00, 0.00, 0.20, 0.70, 0.00, 0.10, 0.00, 0.00, 0.00, 0.00], # Dari Loket Kereta
    [0.00, 0.00, 0.00, 0.00, 0.20, 0.00, 0.70, 0.10, 0.00, 0.00, 0.00, 0.00], # Dari Loket Bus
    [0.00, 0.05, 0.05, 0.05, 0.00, 0.30, 0.20, 0.10, 0.00, 0.00, 0.00, 0.25], # Dari Area Komersial
    [0.00, 0.00, 0.00, 0.00, 0.15, 0.00, 0.00, 0.00, 0.10, 0.75, 0.00, 0.00], # Dari R. Tunggu Kereta
    [0.00, 0.00, 0.00, 0.00, 0.15, 0.00, 0.00, 0.00, 0.10, 0.00, 0.75, 0.00], # Dari R. Tunggu Bus
    [0.05, 0.05, 0.20, 0.20, 0.50, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00], # Dari Toilet dkt. Loket
    [0.00, 0.00, 0.00, 0.00, 0.00, 0.50, 0.50, 0.00, 0.00, 0.00, 0.00, 0.00], # Dari T. dkt. R. Tunggu
    [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 1.00], # Dari Peron Kereta
    [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 1.00], # Dari Halte Bus
    [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 1.00], # Dari Pintu Keluar
])

# Parameter Simulasi
INITIAL_PASSENGERS = 1000  # Jumlah penumpang awal di Pintu Masuk
SIMULATION_STEPS = 30      # Jumlah langkah waktu/iterasi simulasi

# --- TAHAP 2: FUNGSI UNTUK MENJALANKAN SIMULASI ---

def run_simulation(matrix, states, initial_count, steps):
    """
    Menjalankan simulasi Markov Chain.
    Mengembalikan hasil simulasi dalam bentuk DataFrame Pandas.
    """
    # Membuat vektor state awal (semua penumpang di state pertama)
    initial_state_vector = np.zeros(len(states))
    initial_state_vector[0] = initial_count
    
    # Menyimpan histori distribusi penumpang di setiap langkah
    results_history = [initial_state_vector]
    
    current_state_vector = initial_state_vector
    
    # Loop simulasi
    for _ in range(steps):
        # Perkalian matriks untuk mendapatkan state berikutnya
        next_state_vector = current_state_vector @ matrix
        results_history.append(next_state_vector)
        current_state_vector = next_state_vector
        
    # Mengubah hasil ke DataFrame Pandas agar rapi
    results_df = pd.DataFrame(results_history, columns=states)
    results_df.index.name = 'Langkah Waktu'
    return results_df

# --- TAHAP 3: FUNGSI UNTUK VISUALISASI HASIL ---

def plot_results(results_df):
    """
    Membuat dan menampilkan grafik garis dari hasil simulasi.
    """
    plt.style.use('seaborn-v0_8-whitegrid')
    fig, ax = plt.subplots(figsize=(16, 9))

    # Plot setiap state sebagai satu garis
    for state in results_df.columns:
        ax.plot(results_df.index, results_df[state], label=state, marker='o', markersize=4, linestyle='-')
        
    # Pengaturan Tampilan Grafik
    ax.set_title('Simulasi Distribusi Penumpang di Terminal Terpadu', fontsize=18, fontweight='bold')
    ax.set_xlabel('Langkah Waktu (Iterasi)', fontsize=12)
    ax.set_ylabel('Jumlah Penumpang', fontsize=12)
    
    # Menempatkan legenda di luar area plot agar tidak menutupi grafik
    ax.legend(title='States', bbox_to_anchor=(1.02, 1), loc='upper left')
    
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.tight_layout(rect=[0, 0, 0.88, 1]) # Memberi ruang untuk legenda
    
    # Menampilkan plot
    plt.show()

# --- TAHAP 4: EKSEKUSI UTAMA PROGRAM ---

if __name__ == "__main__":
    # 1. Jalankan simulasi
    simulation_results = run_simulation(
        matrix=TRANSITION_MATRIX,
        states=STATES,
        initial_count=INITIAL_PASSENGERS,
        steps=SIMULATION_STEPS
    )
    
    # 2. Tampilkan hasil dalam bentuk tabel di terminal
    print("=" * 50)
    print("      HASIL SIMULASI DISTRIBUSI PENUMPANG")
    print("=" * 50)
    # Tampilkan angka sebagai integer (karena tidak ada setengah penumpang)
    print(simulation_results.round(0).astype(int))
    print("\n")

    # 3. Tampilkan prediksi distribusi akhir
    final_distribution = simulation_results.iloc[-1]
    print("=" * 50)
    print(f"   PREDIKSI DISTRIBUSI AKHIR (SETELAH {SIMULATION_STEPS} LANGKAH)")
    print("=" * 50)
    print(final_distribution.round(2))
    print("\n")
    
    # 4. Tampilkan visualisasi grafik
    print(">>> Menampilkan grafik hasil simulasi... (Tutup jendela grafik untuk keluar)")
    plot_results(simulation_results)
    print(">>> Program selesai.")