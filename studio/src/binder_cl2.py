# -*- coding: utf-8 -*-
"""Circuit Lab pages built from the 2025 University of Chicago invitational test and key. Our own worked solutions."""
import sys
sys.path.insert(0,'src')
import binder_cl as B
from binder_met import kv,h3

def pages():
    P={}
    P['uc']=B.sheet('Past test: Chicago invitational 2025, what it asked',
      'Source: the attached 2025 University of Chicago Division B test and key. 50 minutes, 160 points: 25 multiple choice (2 each), 11 short answer (3 each), 15 long answer, and a 40-point lab.',
      kv([('Tiebreakers','Lab first, then Q50, Q46, Q42. The hardest questions decide ties, so attempt them for partial credit'),
          ('Rule on credit','Short answers: 1 or 2 points for an attempt at a calculation, full credit for the right answer with no work. Show work anyway'),
          ('Units','Units on every number and the right significant figures. Box the final answer')]),
      h3('Multiple choice: what came up'),
      kv([('History','Volta (first chemical battery), Ohm, Faraday (induction, motor and generator), Coulomb (measured k)'),
          ('Formulas','RMS of a sine wave is Vpeak / √2. Coulomb’s k = 1 / (4πε₀). Farad = kg⁻¹ m⁻² s⁴ A²'),
          ('Ohm and power','V = IR, I = V/R, P = V²/R. Plain numbers: 40 Ω at 0.1 A, 110 V across 2,200 Ω, 5 V across 2.2 kΩ'),
          ('LED resistor','(5 V − 2 V) / 20 mA = 150 Ω in series'),
          ('Mains and sources','US outlet is 120 V AC. Wind turbines produce AC'),
          ('Logic','NAND and NOR are universal'),
          ('Control devices','Remote for a big load: relay. Overcurrent, big budget: breaker. Water electronics: GFCI. Beep: push button. Two places: three-way. Two presets plus off: SP3T'),
          ('Other','Blue LEDs took longest to make (high energy). Photodiode is the light-to-current counterpart. Loop sum of voltages is 0')]),
      h3('Short and long answers: what came up'),
      kv([('Definitions','RMS, Kirchhoff’s current law, tetany, how a relay works, how an ammeter works'),
          ('Meters','Voltmeter in parallel, ammeter in series (it has a tiny internal resistor, so in parallel it shorts the circuit)'),
          ('Fuse','A dead multimeter: check the fuses on the back, replace a blown one. Fuse identification from a picture'),
          ('Magnetism','Right-hand rule for the field around a wire; field lines around two parallel wires; a wire that floats in a magnetic field'),
          ('Circuit analysis','Thevenin equivalents, series, parallel and multi-source networks, capacitor charging, flip-flop and NOR rewrite'),
          ('Lab','Build a three-way switch for an LED from two SPDT switches. See the lab page in the hands-on tab')]))
    P['ucw']=B.sheet('Past test: worked solutions (our own work)','Each answer was recalculated here. Where the printed key disagreed, see the key check sheet.',
      B.wk('Q42 Wire in water, 10 minutes','Water: 2 cm × 2 cm cross-section, 5 cm long, 18.2 MΩ·cm.','R = ρL/A = 18.2 MΩ·cm × 5 cm / 4 cm² = 22.75 MΩ. In parallel with 200 Ω the total is about 200 Ω.','P = V²/R = 25/200 = 0.125 W. Energy in 600 s = 75 J.','Mass of water = 20 cm³ = 20 g. ΔT = 75 / (0.020 kg × 4184) = 0.9 °C',ans='22.75 MΩ; about 200 Ω; 75 J; 0.9 °C'),
      B.wk('Q50 Floating copper wire','75 cm long, 0.25 cm radius, 5 A out of the page, ρ = 8.96 g/cm³.','Volume = π(0.25)²(75) = 14.7 cm³, mass = 132 g = 0.132 kg, weight mg = 1.29 N.','B = mg / (IL) = 1.29 / (5 × 0.75) = 0.35 T. Force must point up (+y) for current along +z, so B points along +x.','Voltage: R = ρL/A = (1.68×10⁻⁸)(0.75) / 1.96×10⁻⁵ = 0.64 mΩ, so V = IR = 3.2 mV.','Longer wire: mass and force both scale with length, so B does not change.',ans='0.35 T along +x; 3.2 mV; no change'),
      B.wk('Q41 Capacitor charging','Q(t) = CV (1 − e^(−t/RC)). Curve starts at 0, rises fast, levels off.','Maximum charge is CV. Maximum capacitor voltage is V. Time constant RC.',ans='Q = CV; V'))
    P['ucw2']=B.sheet('Past test: worked solutions, continued','Numbers rechecked here.',
      B.wk('Q45 and Q48','Q45: I = P/V = 18 / 9 = 2.0 A. R = V/I = 4.5 Ω.','Q48: series 6 Ω + 12 Ω = 18 Ω. I = 9/18 = 0.5 A through each.',ans='2.0 A, 4.5 Ω; 0.5 A'),
      B.wk('Q32, Q33, Q24, Q28','Q32: 5 Ω ∥ 10 Ω = 50/15 = 3.33 Ω. At 12 V, I = 12/3.33 = 3.6 A.','Q33: P = V²/R = 225 / 10⁶ = 2.25×10⁻⁴ W = 0.225 mW.','Q24: P = 25 / 2200 = 0.0114 W. Q28: 5 Ω × 10 A = 50 V.',ans='3.33 Ω and 3.6 A; 0.225 mW; 11 mW; 50 V'),
      B.wk('Q29 Two protons at 10⁻¹⁵ m','F = kq²/r² = (8.99×10⁹)(1.6022×10⁻¹⁹)² / (10⁻¹⁵)² = 230 N = 52 lb.','Potential energy U = kq²/r = +2.3×10⁻¹³ J. Like charges give positive energy.',ans='230 N, 52 lb; +2.3×10⁻¹³ J'))
    P['ucd']=B.sheet('Past test: check the printed key before you trust it','Our recalculation of the 2025 Chicago key. These are the entries that did not match. Worth knowing if you practise from this test.',
      kv([('Q4 first chemical battery','Key says C (Faraday). Volta built it in 1800, so A'),
          ('Q8 US outlet','Key says B (240 V DC). The US standard is 120 V AC, C'),
          ('Q20 Coulomb’s constant','Key says B (2πε₀). k = 1/(4πε₀), C'),
          ('Q24 power','Key gives 0.01 J. It is power: about 0.011 W'),
          ('Q29a potential energy','Key shows a negative sign. Two protons repel, so it is positive'),
          ('Q32a total current','Key says 40 A. 12 V / 3.33 Ω = 3.6 A'),
          ('Q33 power','Key says 0.225 mJ. Power is in watts: 0.225 mW'),
          ('Q45 resistance','Key says 13 Ω. R = V/I = 9 / 2 = 4.5 Ω'),
          ('Q6 and Q7 direction','Key follows the battery naming: electrons go anode to cathode, current cathode to anode. For a diode it is the other way round. Read which device the question means')]),
      B.call('Rule for test day.','If your own answer and the key disagree, trust a recalculation with units, then raise it with the supervisor after the event.'))
    P['sw3']=B.sheet('Hands-on playbook: three-way switch for an LED','Source: the lab at the end of the Chicago test (40 points). You get a breadboard, an LED, resistors and two SPDT switches.',
      h3('Plan'),
      kv([('Goal','Either switch turns the LED on or off, whatever the other is doing'),
          ('Wire 1','Battery positive to the common (middle) pin of switch 1'),
          ('Wire 2 and 3','The two outer pins of switch 1 go to the two outer pins of switch 2, one wire each. These are the travelers'),
          ('Wire 4','Common pin of switch 2 to the resistor, then the LED long leg (anode)'),
          ('Wire 5','LED short leg (cathode) to battery negative'),
          ('Resistor','R = (supply − LED voltage) / current. 5 V supply, 2 V red LED, 20 mA: 150 Ω. If unsure, use a bigger one such as 330 Ω')]),
      h3('Check before you call the supervisor'),
      kv([('Flip test','Flip each switch alone four times. The LED must change state every time'),('Not working','Check the LED direction first. Then the common pins: a common on a traveler spot is the usual mistake'),('Do not','Use SPST switches, skip the resistor, or touch the supply with a loose wire')]),
      B.call('Why it works.','Each switch sends power to one of two wires. The LED is lit only when both switches select the same wire.'))
    return P
if __name__=='__main__':print(len(pages()))
