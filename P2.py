import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
	
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kipas = ctrl.Consequent(np.arange(0, 101, 1), 'kipas')
	
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['sedang'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])
	
# Kelembapan (%)
kelembapan['rendah'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['tinggi'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])
# Kecepatan kipas
kipas['lambat'] = fuzz.trimf(kipas.universe, [0, 0, 50])
kipas['sedang'] = fuzz.trimf(kipas.universe, [30, 50, 70])
kipas['cepat'] = fuzz.trimf(kipas.universe, [60, 100, 100])
	
suhu.view()
kelembapan.view()
kipas.view()
input("Tekan ENTER untuk melanjutkan")
	
rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['rendah'], kipas['lambat'])
rule2 = ctrl.Rule(suhu['sedang'] | kelembapan['sedang'], kipas['sedang'])
rule3 = ctrl.Rule(suhu['panas'] | kelembapan['tinggi'], kipas['cepat'])
	
engine = ctrl.ControlSystem([rule1, rule2, rule3])
system = ctrl.ControlSystemSimulation(engine)
system.input['suhu'] = 30
system.input['kelembapan'] = 80
system.compute()
print("Kecepatan kipas:", system.output['kipas'])