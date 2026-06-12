import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Variabel input
barang_terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga_item = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga_item')
profit = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit')

# Variabel output
stok_makanan = ctrl.Consequent(np.arange(0, 1001, 1), 'stok_makanan')

# Fungsi keanggotaan (disesuaikan dari grafik pada soal)
barang_terjual['rendah'] = fuzz.trimf(barang_terjual.universe, [0, 0, 40])
barang_terjual['sedang'] = fuzz.trimf(barang_terjual.universe, [30, 50, 70])
barang_terjual['tinggi'] = fuzz.trimf(barang_terjual.universe, [60, 100, 100])

permintaan['rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 100])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi'] = fuzz.trimf(permintaan.universe, [200, 300, 300])

harga_item['murah'] = fuzz.trimf(harga_item.universe, [0, 0, 40000])
harga_item['sedang'] = fuzz.trimf(harga_item.universe, [30000, 50000, 80000])
harga_item['mahal'] = fuzz.trimf(harga_item.universe, [70000, 100000, 100000])

profit['rendah'] = fuzz.trimf(profit.universe, [0, 0, 1000000])
profit['sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 2500000])
profit['tinggi'] = fuzz.trapmf(profit.universe, [1500000, 2500000, 4000000, 4000000])

stok_makanan['sedang'] = fuzz.trimf(stok_makanan.universe, [100, 500, 900])
stok_makanan['banyak'] = fuzz.trapmf(stok_makanan.universe, [600, 1000, 1000, 1000])

# Aturan fuzzy
rule1 = ctrl.Rule(
    barang_terjual['tinggi'] &
    permintaan['tinggi'] &
    harga_item['murah'] &
    profit['tinggi'],
    stok_makanan['banyak']
)

rule2 = ctrl.Rule(
    barang_terjual['tinggi'] &
    permintaan['tinggi'] &
    harga_item['murah'] &
    profit['sedang'],
    stok_makanan['sedang']
)

rule3 = ctrl.Rule(
    barang_terjual['tinggi'] &
    permintaan['sedang'] &
    harga_item['murah'] &
    profit['sedang'],
    stok_makanan['sedang']
)

rule4 = ctrl.Rule(
    barang_terjual['sedang'] &
    permintaan['tinggi'] &
    harga_item['murah'] &
    profit['sedang'],
    stok_makanan['sedang']
)

rule5 = ctrl.Rule(
    barang_terjual['sedang'] &
    permintaan['tinggi'] &
    harga_item['murah'] &
    profit['tinggi'],
    stok_makanan['banyak']
)

rule6 = ctrl.Rule(
    barang_terjual['rendah'] &
    permintaan['rendah'] &
    harga_item['sedang'] &
    profit['sedang'],
    stok_makanan['sedang']
)

# Sistem fuzzy
system_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
system = ctrl.ControlSystemSimulation(system_ctrl)

# Input soal
system.input['barang_terjual'] = 80
system.input['permintaan'] = 255
system.input['harga_item'] = 25000
system.input['profit'] = 3500000

system.compute()

print("=== HASIL STUDI KASUS 1 - TOKO HEWAN ===")
print(f"Barang terjual : {system.input['barang_terjual']}")
print(f"Permintaan     : {system.input['permintaan']}")
print(f"Harga per item : Rp {system.input['harga_item']:,.0f}".replace(",", "."))
print(f"Profit         : Rp {system.input['profit']:,.0f}".replace(",", "."))
print(f"Stok makanan   : {system.output['stok_makanan']:.2f}")

# stok_makanan.view(sim=system)
