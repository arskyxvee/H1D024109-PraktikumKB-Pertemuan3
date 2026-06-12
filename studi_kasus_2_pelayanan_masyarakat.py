import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# ==========================================
# STUDI KASUS 2 - PELAYANAN MASYARAKAT
# ==========================================

# Variabel input
ki = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_informasi')
kp = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_persyaratan')
petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'kemampuan_petugas')
sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'ketersediaan_sarpras')

# Variabel output
kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan_pelayanan')

# Fungsi keanggotaan input (sesuai grafik)
for var in [ki, kp, petugas, sarpras]:
    var['tidak_memuaskan'] = fuzz.trapmf(var.universe, [0, 20, 40])
    var['cukup_memuaskan'] = fuzz.trimf(var.universe, [30, 50, 70])
    var['memuaskan'] = fuzz.trapmf(var.universe, [60, 80, 100])

# Fungsi keanggotaan output (sesuai grafik)
kepuasan['tidak_memuaskan'] = fuzz.trapmf(kepuasan.universe, [0, 0, 50, 75])
kepuasan['kurang_memuaskan'] = fuzz.trapmf(kepuasan.universe, [50, 75, 100, 125])
kepuasan['cukup_memuaskan'] = fuzz.trapmf(kepuasan.universe, [100, 150, 250, 275])
kepuasan['memuaskan'] = fuzz.trapmf(kepuasan.universe, [250, 275, 325, 350])
kepuasan['sangat_memuaskan'] = fuzz.trapmf(kepuasan.universe, [325, 350, 400, 400])

# Aturan fuzzy dari soal
rules = [
    ctrl.Rule(ki['tidak_memuaskan'] & kp['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(ki['tidak_memuaskan'] & kp['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(ki['tidak_memuaskan'] & kp['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(ki['tidak_memuaskan'] & kp['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(ki['tidak_memuaskan'] & kp['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(ki['tidak_memuaskan'] & kp['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'], kepuasan['cukup_memuaskan']),
    ctrl.Rule(ki['tidak_memuaskan'] & kp['tidak_memuaskan'] & petugas['memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(ki['tidak_memuaskan'] & kp['tidak_memuaskan'] & petugas['memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan']),
    ctrl.Rule(ki['tidak_memuaskan'] & kp['tidak_memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['cukup_memuaskan']),
    ctrl.Rule(ki['cukup_memuaskan'] & kp['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'], kepuasan['memuaskan']),
    ctrl.Rule(ki['cukup_memuaskan'] & kp['cukup_memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['memuaskan']),
    ctrl.Rule(ki['cukup_memuaskan'] & kp['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat_memuaskan']),
    ctrl.Rule(ki['memuaskan'] & kp['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat_memuaskan']),
]

system_ctrl = ctrl.ControlSystem(rules)
system = ctrl.ControlSystemSimulation(system_ctrl)

# Input soal
system.input['kejelasan_informasi'] = 80
system.input['kejelasan_persyaratan'] = 60
system.input['kemampuan_petugas'] = 50
system.input['ketersediaan_sarpras'] = 90

print("=== HASIL STUDI KASUS 2 - PELAYANAN MASYARAKAT ===")
print(f"Kejelasan informasi  : {system.input['kejelasan_informasi']}")
print(f"Kejelasan persyaratan: {system.input['kejelasan_persyaratan']}")
print(f"Kemampuan petugas    : {system.input['kemampuan_petugas']}")
print(f"Ketersediaan sarpras : {system.input['ketersediaan_sarpras']}")

try:
    system.compute()
    print(f"Kepuasan pelayanan   : {system.output['kepuasan_pelayanan']:.2f}")
    # kepuasan.view(sim=system)
except Exception:
    print("Dengan aturan yang diberikan pada soal, tidak ada rule yang aktif untuk kombinasi input ini.")
    print("Jadi sistem tidak menghasilkan nilai crisp kepuasan pelayanan.")
    print("Solusi: basis aturan perlu ditambah agar mencakup kombinasi input tersebut.")
