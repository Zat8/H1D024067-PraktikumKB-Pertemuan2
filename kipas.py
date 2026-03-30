import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

suhu       = ctrl.Antecedent(np.arange(0, 41, 1),  'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan  = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

suhu['Dingin'] = fuzz.trimf(suhu.universe, [0,  0,  20])
suhu['Sedang'] = fuzz.trimf(suhu.universe, [10, 20, 30])
suhu['Panas']  = fuzz.trimf(suhu.universe, [20, 40, 40])

kelembapan['Rendah']  = fuzz.trimf(kelembapan.universe, [0,   0,  50])
kelembapan['Sedang']  = fuzz.trimf(kelembapan.universe, [25,  50, 75])
kelembapan['Tinggi']  = fuzz.trimf(kelembapan.universe, [50, 100, 100])

kecepatan['Lambat']  = fuzz.trimf(kecepatan.universe, [0,   0,  50])
kecepatan['Sedang']  = fuzz.trimf(kecepatan.universe, [25,  50, 75])
kecepatan['Cepat']   = fuzz.trimf(kecepatan.universe, [50, 100, 100])

aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Rendah'],  kecepatan['Lambat'])
aturan2 = ctrl.Rule(suhu['Sedang'] | kelembapan['Sedang'],  kecepatan['Sedang'])
aturan3 = ctrl.Rule(suhu['Panas']  | kelembapan['Tinggi'],  kecepatan['Cepat'])
aturan4 = ctrl.Rule(suhu['Dingin'] & kelembapan['Tinggi'],  kecepatan['Sedang'])
aturan5 = ctrl.Rule(suhu['Panas']  & kelembapan['Rendah'],  kecepatan['Sedang'])

engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5])
system = ctrl.ControlSystemSimulation(engine)

system.input['suhu']       = 30
system.input['kelembapan'] = 70
system.compute()

print("=" * 45)
print("  SISTEM FUZZY – KECEPATAN KIPAS ANGIN")
print("=" * 45)
print(f"  Input  Suhu        : 30 °C")
print(f"  Input  Kelembapan  : 70 %")
print(f"  Output Kecepatan   : {system.output['kecepatan']:.2f} / 100")
print("=" * 45)

kecepatan.view(sim=system)

import matplotlib.pyplot as plt
plt.show()