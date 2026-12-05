# -*- coding: utf-8 -*-
"""Deep-dive printable sheets (Circuit Lab B, Meteorology B) for the 2027 Division B rules. One topic per printed page."""
import sys
sys.path.insert(0,'src')
from crash import T,UL,_sheet,ON,SN,NO
H2=('Item','Detail')
CL=[]
CL.append(_sheet('Circuit Lab 1: formulas that decide most points','Memorise this page. Units first: convert mA, kΩ, µC to base units before you calculate.',[T([
 ('Ohm’s law','V = I·R &nbsp; I = V/R &nbsp; R = V/I'),
 ('Power','P = V·I = I²R = V²/R (watts). Pick the form that uses what you were given.'),
 ('Energy','E = P·t (joules, t in seconds). 1 kWh = 3.6×10⁶ J. Cost = kW × h × rate.'),
 ('Charge and current','Q = I·t (coulombs). 1 A = 1 C/s. Electrons: N = Q/e, with e = 1.602×10⁻¹⁹ C.'),
 ('Battery capacity','Energy (Wh) = V × Ah. Run time (h) = Ah ÷ A. mAh ÷ 1000 = Ah.'),
 ('Series resistors','R = R₁ + R₂ + … &nbsp; Same current; voltages add.'),
 ('Parallel resistors','1/R = 1/R₁ + 1/R₂ + … &nbsp; Two: R₁R₂/(R₁+R₂) &nbsp; n equal: R/n &nbsp; Same voltage; currents add. Total is always less than the smallest.'),
 ('Voltage divider','V_out = V_in × R₂/(R₁+R₂), with R₂ the resistor you measure across.'),
 ('Current divider (2 branches)','I₁ = I_total × R₂/(R₁+R₂). The smaller resistor takes the larger current.'),
 ('Wire resistance','R = ρL/A. Longer is higher, thicker is lower. Copper ρ ≈ 1.7×10⁻⁸ Ω·m.'),
 ('Coulomb’s law','F = k·q₁q₂/r², k = 8.99×10⁹ N·m²/C². Double r: F ÷ 4. Like charges repel.'),
 ('Electric field','E = F/q = kq/r² (point charge). Direction: away from + charge. Units N/C = V/m.'),
 ('Potential','V = kq/r (point charge). Work W = qV.'),
 ('Significant figures','Keep as many as the least precise given value. Answers are metric unless the question says otherwise.')],H2)])) 
CL.append(_sheet('Circuit Lab 2: series, parallel, dividers, bridges','Method: redraw, simplify from the inside out, then work back out finding V and I at each step.',[T([
 ('Step 1','Mark nodes. Resistors sharing both nodes are in parallel; resistors sharing one node with no branch between are in series.'),
 ('Step 2','Replace each simple group by its equivalent. Redraw. Repeat until one resistor remains.'),
 ('Step 3','I_total = V/R_total. Work back out: a series part gets the same I, a parallel part gets the same V.'),
 ('Example','12 V across 100 Ω in series with (300 Ω ‖ 300 Ω). Parallel pair = 150 Ω; total = 250 Ω; I = 12/250 = 48 mA; across the pair V = 48 mA × 150 = 7.2 V; each 300 Ω carries 24 mA.'),
 ('Short and open','A wire across a resistor removes it (shorted). A broken wire means I = 0 in that branch. An open branch in parallel changes nothing in the others.'),
 ('Balanced bridge','R₁/R₂ = R₃/R_x gives 0 V across the middle meter. Then R_x = R₃·R₂/R₁. Example: 100, 150, 200 gives R_x = 300 Ω.'),
 ('Unbalanced bridge','Find each divider’s middle-node voltage with V_in·R/(R+R), subtract the two for the meter reading.'),
 ('Meter reading across two nodes','Take one node as 0 V, find the other node’s voltage by a divider, report the difference.'),
 ('Checks','Currents leaving a node add up to the current entering. Voltages around a loop add to 0. Power supplied = total power dissipated.'),
 ('Internal resistance','Real battery = ideal source in series with r. V_terminal = EMF − I·r. Under load the terminal voltage drops.')],H2)]))
CL.append(_sheet('Circuit Lab 3: hands-on task playbooks','Eight task types are listed in the rules. Read the question twice, then follow the steps. State units and sig figs.',[T([
 ('Mystery resistor by voltage','Put a known resistor R in series. Measure V across R and V across both. R_x = R × (V_total − V_R)/V_R. The current is the same in both.'),
 ('Power supplied','Measure V across the source and I through the circuit (meter in series). P = V·I. Convert mA to A.'),
 ('Equal-brightness LEDs','Equal current gives equal brightness. Give each LED its own resistor, sized R = (V_s − V_F)/I. Parallel LEDs sharing one resistor will not match.'),
 ('USB charger time','t = battery energy ÷ charger power = (V_batt × Ah) ÷ (V_usb × A). Add efficiency if given: divide by it.'),
 ('Logic from a truth table','Write each row with output 1 as a product term, OR them together, then simplify. Check every row before you build. Use NAND/NOR if gates are limited.'),
 ('Troubleshooting','Check in order: battery voltage, switch and fuse, polarity of LEDs and diodes, loose wire, wrong resistor value, dead meter. Measure voltage across each part: the broken part shows the full supply voltage when open.'),
 ('3-way switch with SPDT','Two SPDT switches: join their two traveller terminals with two wires; the supply goes to the common of one, the load to the common of the other. Flipping either switch toggles the light.'),
 ('Equivalent resistance','Simplify from the inside out. To check with a meter, remove power and measure resistance between the terminals.'),
 ('Meter habits','Volts: in parallel. Amps: in series, red lead in the A jack, and move it back after. Ohms: power off, part isolated. Start on a high range, then step down.'),
 ('Before you finish','Re-read the units asked, the sig figs and the labelled answer line. Return the meter to the OFF position.')],H2)]))
CL.append(_sheet('Circuit Lab 4: diodes, LEDs, PN junctions','Written topic vii. Know the picture and the numbers.',[T([
 ('PN junction','p side: holes (positive carriers). n side: free electrons. At the junction a depletion region forms with a built-in barrier.'),
 ('Forward bias','p side connected to +. Conducts once V exceeds the forward drop. Silicon ≈ 0.7 V.'),
 ('Reverse bias','Depletion region widens. Only a tiny leakage current flows.'),
 ('Symbol','Triangle points from anode to cathode, the bar is the cathode. Current flows with the triangle.'),
 ('LED drops','Red ≈ 1.7–2.2 V, yellow/green ≈ 2.0–2.5 V, blue/white ≈ 2.7–3.6 V. Typical current 10–20 mA.'),
 ('Series resistor','R = (V_s − V_F) / I. Two LEDs in series: subtract both drops. Round up to the next standard value.'),
 ('LED materials','Red/orange/yellow: AlInGaP. Blue/green: InGaN. A photodiode is the reverse: light in, current out.'),
 ('Rectifier','Converts AC to DC. A single diode removes half the wave; a four-diode bridge uses both halves.'),
 ('Diode in a network','Take a node as 0 V. The diode conducts only if the anode is above the cathode by its forward drop. If not, treat it as an open branch.'),
 ('Doping','Add donor atoms (extra electrons) for n-type; acceptor atoms (extra holes) for p-type. Both stay electrically neutral overall.'),
 ('Polarity check','Long leg and the smaller electrode inside = anode. A flat edge on the case marks the cathode.'),
 ('Common error','Using 9 V ÷ R and forgetting the LED drop, or wiring the LED backwards (it stays dark).')],H2)]))
CL.append(_sheet('Circuit Lab 5: digital logic','Written topic viii. Combinational logic only: sequential logic is not tested.',[T([
 ('AND, OR, NOT','AND = 1 only if all inputs 1. OR = 1 if any input 1. NOT inverts.'),
 ('NAND, NOR','NAND = NOT(AND): 0 only if all inputs 1. NOR = NOT(OR): 1 only if all inputs 0.'),
 ('XOR, XNOR','XOR = 1 if inputs differ. XNOR = 1 if inputs match.'),
 ('Universal gates','NAND (or NOR) alone can build every gate. NOT = NAND with inputs tied together. AND = NAND then NOT.'),
 ('De Morgan','NOT(A·B) = A′ + B′ &nbsp; NOT(A+B) = A′·B′. Break the bar, change the operator.'),
 ('Boolean rules','A·1 = A, A+0 = A, A·0 = 0, A+1 = 1, A·A′ = 0, A+A′ = 1, A + AB = A.'),
 ('Half adder','Sum = A XOR B, Carry = A AND B. Full adder adds a carry-in: Sum = A⊕B⊕Cin.'),
 ('Binary to decimal','Place values 1, 2, 4, 8, 16, 32. 11001₂ = 16+8+1 = 25. Decimal to binary: divide by 2 and read the remainders upward.'),
 ('Binary addition','0+0=0, 0+1=1, 1+1=10 (write 0, carry 1), 1+1+1=11. Example: 1011 + 0110 = 10001 (11 + 6 = 17).'),
 ('Truth table size','n inputs give 2ⁿ rows. A 4:1 multiplexer needs 2 select lines; a 16:1 needs 4.'),
 ('Multiplexer','Select lines choose which data input reaches the output: Y = S′·A + S·B for 2:1.'),
 ('From table to circuit','Sum-of-products: one AND term for each row with output 1, then OR them. Simplify before building.')],H2)]))
CL.append(_sheet('Circuit Lab 6: control devices and safety','Written topics vi and the hands-on safety rules.',[T([
 ('Switch types','SPST: on/off. SPDT: one input, two outputs (choose A or B). DPST: two circuits on/off together. DPDT: two circuits switched together (reverse a motor).'),
 ('Relay','A small coil current closes contacts in a separate, larger circuit. A flyback diode across the coil protects the switch.'),
 ('Fuse','In series with the load. The element melts when I is too high. Choose a rating a little above the running current: I = P/V.'),
 ('Standard values','Fuse and breaker ratings: 5, 10, 15, 20, 30 A. Home lighting and outlet circuits are commonly 15 A.'),
 ('Circuit breaker','A resettable fuse using heat or a magnet. GFCI trips on a leak of a few mA between hot and return.'),
 ('Grounding','A ground wire gives a safe path for fault current so the case never stays live. A ground fault is a path from a live conductor to ground.'),
 ('Body currents','About 1 mA: tingle. 10–20 mA: cannot let go (tetany). About 75 mA and up: ventricular fibrillation. Over 1 A: severe burns.'),
 ('Arc flash','A low-impedance fault that bypasses normal resistance gives a huge current arc, intense heat and a blast.'),
 ('Safe habits','Power off before wiring. One hand when probing. Check polarity. No soldering and no mains in the event. Keep batteries away from metal that can short them.'),
 ('Feedback','Negative feedback feeds part of the output back to reduce gain, stabilise it and cut distortion.'),
 ('Motors','Induction motors run slightly slower than the rotating field. Synchronous motors lock to it.')],H2)]))
CL.append(_sheet('Circuit Lab 7: history and static electricity','Written topics i and ii. These are quick points: learn the name, year and idea.',[T([
 ('Franklin (1700s)','Kite experiment, positive and negative charge, lightning rod.'),
 ('Coulomb (1785)','Force between charges: inverse square. Torsion balance.'),
 ('Galvani and Volta','Galvani saw frog legs twitch. Volta built the voltaic pile, the first battery (1800). Its weakness: hydrogen bubbles raised internal resistance.'),
 ('Ørsted (1820)','A current deflects a compass needle: electricity and magnetism are linked.'),
 ('Ampère','Forces between current-carrying wires; the foundation of electrodynamics.'),
 ('Ohm (1827)','V = IR. Criticised at first in Germany because many believed truth came from reasoning, not experiment.'),
 ('Faraday','Electromagnetic induction, the electric field idea, the first generators.'),
 ('Kirchhoff (1845)','Current and voltage laws for circuits.'),
 ('Maxwell and Hertz','Maxwell unified the equations. Hertz produced radio waves (unit: hertz).'),
 ('Boole','Boolean algebra, the basis of digital logic.'),
 ('Charging','Friction moves electrons. Conduction by touch. Induction by nearness with grounding. Polarisation of an insulator lines molecules up without a net charge change.'),
 ('Conductors and insulators','Conductors let charge move (metals). Insulators do not (rubber, glass). Excess charge on a conductor sits on the outside surface.'),
 ('Constants','e = 1.602×10⁻¹⁹ C. k = 8.99×10⁹ N·m²/C². One electron mass 9.11×10⁻³¹ kg.')],H2)]))
CL.append(_sheet('Circuit Lab 8: Kirchhoff, DC and AC basics, units','Topic ix (Kirchhoff) is States/Nationals only. DC and AC basics are on the test; AC theory is not.',[T([
 ('KCL','Sum of currents into a node = sum out. Pick directions, solve, a negative answer just means the opposite direction.'),
 ('KVL','Around any closed loop, voltage rises equal voltage drops. Going through a resistor with the current is a drop (−IR); through a source from − to + is a rise.'),
 ('Two-loop method','Label the currents, write one KCL and one KVL per loop, then solve the two equations. The rules allow two equations at most.'),
 ('Example','Loop 1: 12 − 100·I₁ − 200·(I₁ − I₂) = 0. Loop 2: 6 − 300·I₂ − 200·(I₂ − I₁) = 0. Solve for I₁, I₂.'),
 ('DC vs AC','DC: steady direction (batteries, USB). AC: reverses (wall outlet, 60 Hz in the U.S.). Household appliances run on AC; LEDs and electronics need DC from an adapter.'),
 ('Rectifier','AC to DC. Inverter: DC to AC. Transformer: changes AC voltage.'),
 ('Units','Voltage V, current A, resistance Ω, conductance S (1/Ω), power W, energy J or kWh, charge C, frequency Hz, capacitance F (not on this test).'),
 ('Prefixes','p 10⁻¹², n 10⁻⁹, µ 10⁻⁶, m 10⁻³, k 10³, M 10⁶.'),
 ('Resistor colour code','Black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, grey 8, white 9. Two digits, a multiplier, then tolerance (gold 5%, silver 10%).'),
 ('Not on this test','Capacitance, inductance, AC theory, frequency analysis, Thevenin and Norton, oscilloscopes, sequential logic, 3-phase, other semiconductors.')],H2)]))
MT=[]
MT.append(_sheet('Meteorology 1: station models and METAR','Reading these correctly is the fastest source of points.',[T([
 ('Station model pressure','Three digits: tenths of mb. 998 → 999.8 mb. 132 → 1013.2 mb. If the first digit is 5 or more, put 9 in front; if 4 or less, put 10 in front.'),
 ('Pressure tendency','The number and arrow show the 3-hour change. Falling quickly ahead of a front or storm.'),
 ('Wind barb','The staff points toward where the wind comes from. Short barb 5 kt, long barb 10 kt, flag 50 kt. Add the barbs.'),
 ('Sky cover','Empty circle clear, half filled scattered/broken, full filled overcast, X sky obscured.'),
 ('Temperature and dew point','Left upper number is temperature, left lower is dew point. A small spread means fog or cloud.'),
 ('METAR order','Station, time (Z), wind (dddff G gust KT), visibility SM, weather, sky, temperature/dew point, altimeter, remarks.'),
 ('Examples','18025G35KT = from 180° at 25 kt, gusts 35. VIS 1/2SM FG = half mile of fog. VV003 = vertical visibility 300 ft. A2980 = 29.80 inHg.'),
 ('Weather codes','RA rain, SN snow, TS thunderstorm, FG fog, BR mist, HZ haze, FZ freezing, SH showers, + heavy, − light.'),
 ('Sky codes','FEW (1–2/8), SCT (3–4/8), BKN (5–7/8), OVC (8/8). Heights in hundreds of feet: BKN015 = 1,500 ft. The ceiling is the lowest BKN or OVC.'),
 ('Flight categories','VFR: ceiling above 3,000 ft and visibility above 5 SM. MVFR: 1,000–3,000 ft or 3–5 SM. IFR: 500–1,000 ft or 1–3 SM. LIFR: below those. The basic legal VFR minimum is 3 SM and a 1,000 ft ceiling (past tests use this).'),
 ('Temperature/dew point','12/11 means 12 °C and 11 °C. M05 means −5 °C.'),
 ('Conversions','1 kt = 1.15 mph = 1.85 km/h. 1 m/s = 1.94 kt. 29.92 inHg = 1013.25 mb = 1013.25 hPa.')],H2)]))
MT.append(_sheet('Meteorology 2: calculations and rules of thumb','Write the formula, then the numbers, then the unit.',[T([
 ('Dry adiabatic lapse','9.8 °C/km (5.5 °F per 1000 ft) for unsaturated rising air.'),
 ('Moist adiabatic lapse','About 6 °C/km (3.3 °F per 1000 ft) once saturated.'),
 ('Standard lapse rate','6.5 °C/km average environment.'),
 ('LCL (cloud base)','Height ≈ 125 m × (T − Td in °C), or about 227 ft per °F. Example: 25 °C and 15 °C gives 1250 m.'),
 ('Relative humidity','Actual vapour ÷ saturation vapour at that temperature. Warm air holds more vapour. At the dew point RH is 100%.'),
 ('Latent heat','Q = m·L. Vaporise: 2260 J/g. Melt: 334 J/g. Heating: Q = m·c·ΔT, with c = 4.2 J/g·°C for water.'),
 ('Wind chill (°F, mph)','35.74 + 0.6215T − 35.75V⁰·¹⁶ + 0.4275T·V⁰·¹⁶, for T ≤ 50 °F and V ≥ 3 mph.'),
 ('Lightning distance','5 seconds per mile, 3 seconds per km, from flash to thunder.'),
 ('Speed, time, distance','Speed = distance ÷ time. A cell moved 30 km in 45 min: 40 km/h.'),
 ('Geostrophic idea','Wind blows parallel to isobars with low pressure on the left in the Northern Hemisphere. Closer isobars give stronger wind.'),
 ('Coriolis','Changes direction, not speed. Zero at the equator, strongest at the poles. Hurricanes rotate counter-clockwise in the north.'),
 ('Snow load','Water weighs 62.4 lb/ft³. Load = depth (ft) × 62.4 × water fraction (snow is often about 10% water).'),
 ('Pressure with height','Falls roughly 1 mb per 10 m near the ground. 500 mb is near 5,500 m. 850 mb is near 1,500 m. 300 mb is the jet level near 9,000 m.')],H2)]))
MT.append(_sheet('Meteorology 3: upper air, skew-T, instability','Skew-T curves, LCL and CAPE are States/Nationals topics. Read the picture, then the rules.',[T([
 ('Skew-T basics','Temperature (right line) and dew point (left line) against pressure. Wind barbs on the right. Isotherms slant to the right.'),
 ('Saturated layer','Lines close together: near saturation, cloud likely. Far apart: dry.'),
 ('Inversion','Temperature rises with height. Stable air, traps pollution and fog. A warm nose is a layer above freezing.'),
 ('Winter precipitation type','All below freezing: snow. Warm nose aloft and a deep cold layer below: ice pellets (sleet). Warm nose and a thin cold layer: freezing rain. Warm all the way: rain.'),
 ('Parcel terms','LCL: where a rising parcel saturates. LFC: where it becomes warmer than its surroundings. EL: where it stops rising. CIN: the energy barrier below the LFC. CAPE: energy above the LFC.'),
 ('CAPE guide','Under 1000 J/kg weak, 1000–2500 moderate, 2500–4000 strong, over 4000 extreme.'),
 ('Lifted index','Negative = unstable. Below −6 is very unstable.'),
 ('Upper charts','850 mb: low-level moisture and temperature. 500 mb: steering flow, troughs and ridges. 300 mb: jet streams.'),
 ('Troughs and ridges','Trough: lows aloft, cyclonic, lifting ahead of it. Ridge: highs aloft, sinking, clear and warm. Heat domes are strong ridges.'),
 ('Advection','Wind blowing from warmer toward colder air is warm advection (warming, lifting). Wind from colder toward warmer is cold advection (cooling, sinking).'),
 ('Divergence','Upper-level divergence above surface convergence sustains a mid-latitude cyclone.'),
 ('Instrument','Upper-air data come from a rawinsonde, a balloon with a radiosonde.')],H2)]))
MT.append(_sheet('Meteorology 4: thunderstorms and severe weather','Ingredients: moisture, instability, lift and (for severe) wind shear.',[T([
 ('Storm types','Single cell: short, weak shear. Multicell: new cells replace old ones, straighter hodograph. Supercell: rotating updraft (mesocyclone), strong shear, curved clockwise hodograph.'),
 ('Severe criteria','Hail 1 inch (quarter) or larger, or wind 58 mph (50 kt) or more, or a tornado.'),
 ('Hail sizes','Pea 0.25 in, penny 0.75, quarter 1.00, golf ball 1.75, baseball 2.75, softball 4.00.'),
 ('Hail ingredients','Strong updraft, low freezing level, large CAPE, cold temperatures aloft.'),
 ('Supercell anatomy','Updraft, rear-flank downdraft, hook echo, wall cloud, bounded weak echo region (BWER). The flanking line shows the inflow.'),
 ('Clouds','Wall cloud: rotating lowering under the updraft. Shelf cloud: wedge at the front edge of outflow. Scud: low ragged cloud, harmless. Funnel: condensation reaching down. Mammatus: pouches under the anvil.'),
 ('Downbursts','Microburst < 2.5 miles across. Wet: heavy rain. Dry: virga and little rain.'),
 ('Derecho','Long-lived line of severe straight-line wind, bow echo on radar, damage swath at least 250 miles.'),
 ('Lightning','Cloud-to-ground strikes follow charge separation. 30-30 rule: go indoors if thunder within 30 s and wait 30 min after the last.'),
 ('SPC outlook','TSTM, then Marginal, Slight, Enhanced, Moderate, High risk. Watch: conditions favourable. Warning: occurring or imminent.'),
 ('Safety','Indoors, away from windows. Leave cars and mobile homes for a sturdy building. Lowest floor, interior room for tornadoes. Turn around, do not drown, for flooded roads.')],H2)]))
MT.append(_sheet('Meteorology 5: tornadoes and radar','Data interpretation is at least half of the test. Practise reading the image slowly.',[T([
 ('EF scale (mph)','EF0 65–85, EF1 86–110, EF2 111–135, EF3 136–165, EF4 166–200, EF5 over 200.'),
 ('Radar velocity','Green is toward the radar, red is away. Adjacent strong green and red form a couplet showing rotation.'),
 ('Rotational velocity','Vrot = (V_out + V_in) ÷ 2. Example: 40 kt away and 20 kt toward gives 30 kt.'),
 ('Radial velocity','Radar sees only motion toward or away. Perpendicular motion reads zero.'),
 ('Reflectivity','dBZ shows intensity. Hail above about 55 dBZ. A hook echo marks a possible tornado.'),
 ('Dual-pol','Correlation coefficient (CC) drop inside a hook shows debris, a tornado debris signature. ZDR shows drop shape.'),
 ('Other signatures','TVS: tight rotation. Three-body scatter spike: large hail. BWER: strong updraft.'),
 ('Tornado steps','Watch, then warning, then take shelter. Warning means a tornado is on the ground or radar shows rotation.'),
 ('Tornado types','Supercell, landspout, waterspout. Funnel is a tornado only when it touches the ground.'),
 ('Fujita damage','Rated by damage, not by funnel size. Rating comes after a survey.'),
 ('Satellite','Infrared: colder cloud tops are higher and brighter. Visible: only in daylight. Water vapour channel shows upper moisture.'),
 ('Doppler range','Maximum unambiguous velocity limits what the radar can show; folding creates false patterns.')],H2)]))
MT.append(_sheet('Meteorology 6: hurricanes, winter, wind, heat, floods','Storm-event topics. Know the scales and the watch/warning words.',[T([
 ('Saffir-Simpson (mph)','Cat 1 74–95, Cat 2 96–110, Cat 3 111–129, Cat 4 130–156, Cat 5 157 or more.'),
 ('Hurricane ingredients','Sea surface at least 26.5 °C, low wind shear, moist air, away from the equator so Coriolis works.'),
 ('Structure','Eye (calm, sinking), eyewall (strongest winds), spiral rainbands. The right front quadrant is strongest.'),
 ('Watches and warnings','Hurricane watch: possible within 48 h. Warning: expected within 36 h. Storm surge is the leading killer.'),
 ('ENSO','El Niño raises Atlantic shear, so fewer hurricanes. La Niña lowers it, so more.'),
 ('Winter storms','Blizzard: wind ≥ 35 mph and visibility under ¼ mile for 3 h. Lake-effect snow needs cold air over warm water. Nor’easter: coastal low.'),
 ('Winter precipitation','Snow, sleet (ice pellets), freezing rain. Freezing rain is the most damaging for ice build-up.'),
 ('Downslope winds','Chinook: warm, dry, west of the Rockies. Santa Ana: warm, dry, from the Great Basin. Katabatic: cold air downslope. Anabatic: upslope.'),
 ('Sea breeze','Day: from sea to land. Night: land breeze, from land to sea.'),
 ('Drought and heat','Heat dome: strong high pressure. Heat index combines temperature and humidity. Drought rises with long dry spells.'),
 ('Floods','Flash flood: within 6 hours of heavy rain. Six inches of moving water can knock you down; 12 inches can float a car.'),
 ('Beaufort','Gale is Beaufort 8, 34–40 kt. Storm is 10, hurricane force is 12.')],H2)]))
CL.append(_sheet('Circuit Lab 9: what a real past test asked (Monta Vista Invitational, Nov 2025)','Source: the answer key in your Drive folder. About 40 short items (2 pts) plus 9 free-response items (10–15 pts). Paraphrased.',[T([
 ('Energy from a source','12 V battery on a 50 Ω resistor for 8 s: about 23 J (P = V²/R, then × t).'),
 ('Balanced bridge','R1 = 100 Ω, R2 = 150 Ω, R3 = 200 Ω, meter 0 V: Rx = 300 Ω.'),
 ('Multimeter in a divider','A free-response item asked for a meter reading from a series-parallel network (answer 144 mV): find node voltages with dividers, then subtract.'),
 ('Diode in a network','Cathode at 8 V, anode at 0 V: no current. A variable resistor sets when the anode rises above the cathode (answers 100 Ω with the switch open, 150 Ω closed).'),
 ('Safety','Home lighting fuse 15 A. Over about 75 mA: ventricular fibrillation. Tetany: muscles locked by low-frequency AC. Arc flash: low-impedance fault, high-current arc. Ground fault: conducting path to ground. High-voltage breakers use SF₆ gas.'),
 ('History','Volta’s cell: hydrogen bubbles raised internal resistance. Ørsted: compass deflected by a current. Faraday: first to propose the electric field. Ohm: criticised because many Germans thought truth came from reasoning alone.'),
 ('Semiconductors','n side: free electrons. Extra-electron dopant makes n-type. Blue LED: InGaN. Red LED drop: 1.7–2.2 V. Photodiode: light to current. Rectifier: AC to DC.'),
 ('Relays and switches','SPDT gives two outputs from one input. A relay is an electromagnet switch.'),
 ('Symbols','Questions showed DC source, battery, fuse, resistor, rheostat, potentiometer, diode, LED and capacitor symbols. Learn them from your notes.'),
 ('Feedback','Negative feedback stabilises gain and reduces distortion (asked twice).'),
 ('Magnetism and induction','Moving a magnet through a coil turns magnetic into electrical energy. A magnet falling through a metal tube is slowed by eddy currents. Meissner effect: superconductors expel fields.'),
 ('Motors','Synchronous motor locks to the field. Induction motor runs slightly slower.'),
 ('Skip for 2027','Capacitor charge, dielectrics, transformers, dipole torque, Hall effect and RC time constants appeared, but the 2027 rules leave them out.')],H2)]))
MT.append(_sheet('Meteorology 7: what a real past test asked (Monta Vista Invitational, Nov 2025)','Source: the answer key in your Drive folder: 100 one-point items, then about 40 free-response items. That test was broader than severe storms, so the severe items below are the ones that carry over.',[T([
 ('Severe items','Dry microburst: virga. Heat dome: high pressure. Supercell on radar produces tornadoes. Three hodograph questions. Wall cloud vs shelf cloud vs scud. CAPE: positive buoyancy, cumulus and cumulonimbus. Hail needs CAPE and a low freezing level. Santa Ana and Chinook winds.'),
 ('Warnings','Blizzard warning (¼ mile, 45 mph). Hurricane watch (hurricane winds possible within 48 h).'),
 ('Charts and data','Station models (13 kt wind, fog, thunderstorm with rain). Upper-air chart: 500 mb, trough, ridge, subtropical jet. Weather-balloon data: altitude, pressure, temperature, dew point, wind barbs. IDF curve. Radar images.'),
 ('Skew-T (long answers)','Name: skew-T log-P (Herlofson, 1947). Warm nose near 900–800 mb over arctic air: snow melts, then refreezes as ice pellets. A thinner cold layer gives freezing rain. Close temperature and dew point lines mean saturated air.'),
 ('METAR','VIS 1/2SM FG (not VFR; needs 3 SM and a 1,000 ft ceiling). VV003 (300 ft vertical visibility). A2980 (29.80 inHg). +RA BR BKN015 OVC030 12/11 (heavy rain, mist, clouds at 1,500 and 3,000 ft).'),
 ('Calculations','Boil 0.5 kg of water at 20 °C: 4.2 J/g·°C × 80 °C plus 2260 J/g × 500 g, about 1300 kJ. Humidity from a saturation chart. Dew point from the chart. LCL from T − Td. Snow load from depth × 62.4 lb/ft³.'),
 ('Instruments','Anemometer and vane, pyranometer, temperature sensor, snow depth sensor, snow pillow, instrument shelter, precipitation gauge, sling psychrometer, ceilometer, rawinsonde.'),
 ('Fundamentals that appeared','Ozone in the stratosphere. Troposphere and mesosphere cool with height. Clouds reflect most sunlight. Coriolis changes direction. Perihelion in January. Doldrums. Winter jet moves south. Radial velocity is zero for perpendicular motion.'),
 ('Fog and winds','Radiation fog: long nights, light breeze. Advection fog: warm moist air over a cold surface. Katabatic: downslope. Mountain breeze flows downslope at night.'),
 ('Free-response skills','Three branches of meteorology: physical, dynamic, synoptic. Why clouds stay aloft: vapour is lighter than air. Virga comes from Latin for “rod”. Wet-bulb thermometer: wet cloth on the bulb.')],H2)]))
INTRO='''<div class="wrap hc cc"><h1 class="noprint">Deep-dive sheets</h1>
<div class="actions noprint"><button class="btn" id="pr" type="button">Print these sheets</button><a class="btn alt" href="/guides/crash-course/deep-dive.pdf">Download as PDF</a><a class="btn alt" href="/guides/crash-course/">Back to the crash course</a></div>
<p class="noprint">Sixteen pages: nine for Circuit Lab, then seven for Meteorology. Letter paper, with room on the left for a three-hole punch. Circuit Lab notes can be loose pages. Meteorology needs a three-ring binder with everything on the rings. Always check numbers against your own notes before relying on them.</p>
'''+''.join(CL)+''.join(MT)+'</div>'
