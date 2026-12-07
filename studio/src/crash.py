# -*- coding: utf-8 -*-
"""Crash course (Skyvolt) for Circuit Lab B, Meteorology B, Hovercraft B, written from the 2027 Division B rules.
Two pages: BODY (study page) and BINDER (print sheets for a binder). Static HTML, no inline script or style (CSP)."""
def T(rows,head=('Topic','What to know')):
    return '<div class="tbl"><table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>'%(head[0],head[1],''.join('<tr><td>%s</td><td>%s</td></tr>'%r for r in rows))
def UL(items):return '<ul>'+''.join('<li>%s</li>'%i for i in items)+'</ul>'
def D(title,inner,open_=True):return '<details class="acc"%s><summary>%s</summary><div class="accb">%s</div></details>'%(' open' if open_ else '',title,inner)
ON='<span class="bd on">On the test</span>';SN='<span class="bd sn">States/Nationals only</span>';NO='<span class="bd no">Not tested</span>'


import html as _h
def QC(items,sid):
    out=['<div class="qs" data-sid="%s"><p class="qsum" role="status" aria-live="polite">0 of %d correct</p>'%(sid,len(items))]
    for i,it in enumerate(items):
        if it[0]=='n':
            _,q,a,tol,ex=it
            out.append('<div class="qc" data-k="n" data-a="%s" data-t="%s" data-e="%s"><p><b>%d.</b> %s</p><label class="sr" for="%s-%d">Your answer</label><input id="%s-%d" type="text" inputmode="decimal" autocomplete="off" placeholder="number"> <button type="button" class="btn sm">Check</button><p class="fb" role="status" aria-live="polite"></p></div>'%(a,tol,_h.escape(ex,quote=True),i+1,q,sid,i,sid,i))
        else:
            _,q,opts,ex=it
            b=''.join('<button type="button" class="opt"%s>%s</button>'%(' data-ok="1"' if j==0 else '',o) for j,o in enumerate(opts))
            out.append('<div class="qc" data-k="m" data-e="%s"><p><b>%d.</b> %s</p><div class="opts">%s</div><p class="fb" role="status" aria-live="polite"></p></div>'%(_h.escape(ex,quote=True),i+1,q,b))
    out.append('</div>');return ''.join(out)
def QS(items):
    r=[]
    for it in items:
        if it[0]=='n':r.append('<li>%s <i>Answer: %s.</i></li>'%(it[1],it[2]))
        else:r.append('<li>%s <i>Answer: %s.</i></li>'%(it[1],it[2][0]))
    return '<ol>'+''.join(r)+'</ol>'
def CHK(cid,items):
    return '<div class="cl" data-cid="%s"><p class="prog" role="status" aria-live="polite"></p><ul class="cll">%s</ul><button type="button" class="btn alt sm clr">Clear ticks</button></div>'%(cid,''.join('<li><label><input type="checkbox" data-i="%d"> <span>%s</span></label></li>'%(i,t) for i,t in enumerate(items)))

# ---------------- CIRCUIT LAB B ----------------
CL_RULES=UL([
 '<b>What it is:</b> a written test plus hands-on stations about electricity and electronics. Team of up to 2, about 50 minutes.',
 '<b>Bring:</b> pencils and two Class III calculators. Notes on paper, any size, any form: binders, folders, sheet protectors, lamination and tabs are all fine, and you may pull pages out and use them at any time. You may use your own basic multimeter if the supervisor agrees. The supervisor provides every hands-on supply.',
 '<b>Score:</b> highest score wins. The written test is 50–75% of the score and the hands-on part 25–50%. Preselected questions break ties.',
 '<b>Units:</b> answers must be metric with sensible significant figures unless the question says otherwise.',
 '<b>Safety:</b> no soldering, no high-power circuits and no AC circuits in the hands-on part.'])
CL_TOPICS=T([
 ('1. History %s'%ON,'Ampère, Coulomb, Kirchhoff, Volta, Ohm, Hertz, Boole.'),
 ('2. Charge and fields %s'%ON,'Electric charge, fields, static electricity (sources and hazards), Coulomb’s law.'),
 ('3. DC and AC %s'%ON,'Characteristics, sources, uses and hazards of direct and alternating current. (Not AC circuit theory.)'),
 ('4. Quantities %s'%ON,'Current, voltage, resistance, power and energy: concepts, calculations and units.'),
 ('5. DC circuits %s'%ON,'Series and parallel, open and short circuits, Ohm’s law, schematics.'),
 ('6. Control devices %s'%ON,'Switches, relays, fuses, ground fault circuit interrupters (GFCIs), breakers.'),
 ('7. PN junctions %s'%ON,'Silicon PN junctions, diodes and LEDs.'),
 ('8. Digital logic %s'%ON,'Gates, truth tables, universal gate sets, Boolean expressions, De Morgan’s law, combinational circuits such as multiplexers and adders.'),
 ('9. Kirchhoff analysis %s'%SN,'Circuit analysis with Kirchhoff’s voltage and current laws.'),
 ('Left out %s'%NO,'Capacitance, inductance, AC circuit theory, frequency, Norton and Thevenin equivalents, oscilloscopes, sequential logic and clocks, three-phase power, other semiconductors and other non-linear devices.'),
 ('Math allowed','Algebra, systems of up to two equations, simple geometry for directions, binary numbers and binary addition, Boolean logic. No trigonometry, complex numbers, matrices or calculus.')],('Written test topics','Plain-language summary'))
CL_KNOW=T([
 ('Ohm and power','V = IR. P = VI = I²R = V²/R. Energy E = P·t. Charge Q = I·t. 1 kWh = 3.6 million joules.'),
 ('Series','Same current. Voltages add. R_total = R₁ + R₂ + …'),
 ('Parallel','Same voltage. Currents add. 1/R = 1/R₁ + 1/R₂ + … Two resistors: R₁R₂/(R₁+R₂). n equal resistors: R/n. Adding a parallel path always lowers the total resistance.'),
 ('Open and short','Open circuit: a break, so no current. Short circuit: a path of almost no resistance, so a very large current and heat.'),
 ('Voltage divider','V_out = V·R₂/(R₁+R₂). A load across R₂ lowers V_out.'),
 ('Real battery','Terminal voltage = EMF − I·r (r is the internal resistance). Batteries in series add voltage; in parallel they keep the voltage and share the current.'),
 ('Coulomb’s law','F = kq₁q₂/r², k ≈ 8.99×10⁹ N·m²/C². Like charges repel, opposite attract. Double the distance → one quarter the force.'),
 ('Charging','Friction, conduction (contact) and induction. A grounded conductor drains charge. Static shocks are high voltage but tiny energy.'),
 ('DC and AC','DC flows one way (batteries, USB chargers). AC reverses direction (US wall power 120 V at 60 Hz). About 0.1 A through the body can be dangerous, so current, not just voltage, is the hazard.'),
 ('Control devices','Switch: opens or closes a path (SPST one path, SPDT two paths). Relay: a small current in a coil switches a separate circuit. Fuse: a wire that melts when the current is too high, wired in series. Breaker: a resettable fuse. GFCI: trips when the current leaving and returning differ by a few milliamps (a leak through a person).'),
 ('Diodes, LEDs','Silicon diode drops about 0.6–0.7 V forward and blocks in reverse. An LED drops about 1.8–3.3 V and needs a series resistor: R = (Vs − Vf)/I. LED polarity matters: the long leg is the anode (+).'),
 ('Gates','AND: 1 only if all inputs are 1. OR: 1 if any input is 1. NOT: flips. NAND = NOT(AND). NOR = NOT(OR). XOR: 1 when the inputs differ. NAND alone (or NOR alone) can build every other gate: they are universal.'),
 ('Boolean','De Morgan: NOT(A·B) = NOT A + NOT B and NOT(A + B) = NOT A · NOT B. A + A·B = A. A·NOT A = 0.'),
 ('Combinational','Mux (2-to-1): Y = NOT S · A + S · B. Half adder: sum = A XOR B, carry = A AND B. Full adder: sum = A ⊕ B ⊕ Cin, carry out = A·B + Cin·(A ⊕ B).'),
 ('Binary','Place values 1, 2, 4, 8, 16… Add like decimal: 1+1 = 10 (write 0, carry 1). Example 0110 + 0011 = 1001 (6 + 3 = 9).'),
 ('Kirchhoff %s'%SN,'At a node, current in = current out. Around a loop, the voltage rises and drops add to zero. Write one equation per loop or node and solve (no more than two unknowns on the test).'),
 ('History cheat','Ampère: current and magnetism, unit ampere. Coulomb: force between charges. Kirchhoff: circuit laws. Volta: first battery, unit volt. Ohm: V = IR, unit ohm. Hertz: radio waves, unit hertz. Boole: Boolean algebra.')])
CL_HANDS=T([
 ('Mystery resistor, voltage only','Put a known resistor R in series with the unknown across the supply. Measure the voltage across each. R_x = R × V_x / V_known (same current flows through both).'),
 ('Power supplied','P = V × I. Measure V across the circuit and I with the meter in series, or use V²/R. Give watts.'),
 ('Two LEDs equally bright','Equal current means equal brightness. Use two identical LEDs, each with its own identical resistor (parallel branches) or one after the other in series (same current).'),
 ('USB charger label','Read each output mode (volts and amps). Power = V × A. Time ≈ battery energy ÷ charger power, where energy (Wh) = battery volts × amp-hours. Real chargers lose some energy, so the true time is a little longer.'),
 ('Truth table to circuit','Find the rows where the output is 1, write each as an AND of inputs (use NOT where the input is 0), OR them together, simplify if you can, wire it, then test every row.'),
 ('Troubleshooting','Check power and polarity first, then loose breadboard wires and the wrong row. Measure the voltage point by point: the place where it vanishes is the fault. Check for a shorted or open part.'),
 ('3-way switch (2 SPDT)','Source to the common of switch 1. Join the two other terminals of switch 1 to the matching two terminals of switch 2 with two “traveller” wires. Lamp from the common of switch 2 back to the source. Flipping either switch toggles the lamp.'),
 ('Equivalent resistance','Break it into series and parallel groups. Two equal resistors in parallel give half. Two 100 Ω in series, in parallel with a third 100 Ω, give 66.7 Ω. Check with the meter, power OFF.'),
 ('Meter and breadboard','Voltage: meter in parallel. Current: meter in series (move the red lead to the A jack, never across a supply). Resistance: power off, part isolated. A breadboard row of five holes is connected; the middle gap is not; the side rails run lengthwise.')],('Hands-on station','How to do it'))
CL_TRAPS=UL(['Prefix slips: µ = 10⁻⁶, m = 10⁻³, k = 10³. Convert first.','Stopping early: power when energy is asked, current when voltage is asked.','Writing a metric answer with the wrong number of significant figures.','Measuring current with the meter in parallel (it acts like a short circuit).','Forgetting LED polarity or the series resistor.'])
CL_CHECK='<ol><li>6 Ω and 3 Ω in parallel, 12 V across them. Total current?</li><li>NAND with inputs 1 and 1?</li><li>A 9 V supply, a 2 V LED, 20 mA. Resistor?</li><li>Charge 2 µC and 4 µC, 3 cm apart. Force direction?</li></ol><p><b>Answers:</b> 1) R = 2 Ω so 6 A. 2) 0. 3) 350 Ω. 4) Repel (same sign).</p>'

# ---------------- METEOROLOGY B ----------------
MET_RULES=UL([
 '<b>What it is:</b> interpret weather maps, graphs, images, photos, charts and tables about severe weather and storms. Written exam or stations. Team of up to 2, about 50 minutes.',
 '<b>Bring:</b> pencils, two Class II calculators and <b>one three-ring binder</b> of any size. Sheet protectors, lamination, tabs and labels are fine. Everything must be attached on the rings. At stations, <b>nothing may be removed from the binder</b>.',
 '<b>Must have in the binder:</b> a U.S. map with the state names.',
 '<b>At least half</b> of the questions are about reading data shown in maps, graphs, images, charts or tables.',
 '<b>Stations:</b> you cannot go back to a station, but you may add to or change your earlier answers while at other stations.'])
MET_TOPICS=T([
 ('Observations %s'%ON,'ASOS and mesonets, radiosondes, buoys, Doppler radar (base and composite reflectivity, base velocity, correlation coefficient, storm-relative motion, wind profiles), aircraft, satellite (water vapor, visible, infrared).'),
 ('Forecast data %s'%ON,'Surface maps, station models and METAR; 2022–2027 case data; hodographs; computer model forecasts; Stüve diagrams.'),
 ('Skew-T, LCL, CAPE %s'%SN,'Skew-T diagrams, lifting condensation level, convective available potential energy, intensity-duration-frequency curves.'),
 ('Ingredients %s'%ON,'Jet streams, stability, air masses, fronts, wind shear, atmospheric rivers, drylines, ocean influence (fetch, heat content, storm wakes) and topography.'),
 ('Clouds, drought, heat %s'%ON,'Severe-weather cloud types; drought and heat wave definitions, causes and effects.'),
 ('Precipitation %s'%ON,'Snow, sleet, hail (size matters), freezing rain, flooding (flash, stream, river, urban), debris flows, snow loads, travel impacts; formation processes.'),
 ('Lightning, thunderstorms %s'%ON,'Cloud electrification; single cell, multicell, supercell, MCC; structure and life cycle.'),
 ('Winds %s'%ON,'Straight-line winds, downdrafts, downbursts, microbursts, gust fronts, squall lines, derechos, downslope winds; how radar shows them.'),
 ('Tornadoes %s'%ON,'Life cycle, tracks, timing, F and EF scales, radar signs: hook echo, bow echo, tornadic vortex signature, debris ball.'),
 ('Hurricanes %s'%ON,'Stages, seasons, tracks, structure, Saffir-Simpson scale, storm surge, effects of shear, topography, ENSO and pressure systems; eye, eyewall, spiral bands.'),
 ('Winter storms, hazards, safety %s'%ON,'Blizzards, nor’easters, lake-effect snow, ice storms; hazards of each; NWS watches and warnings; reliable sources.')],('Topic','What is covered'))
MET_ROWS=[
 ('Ingredients','Moisture, instability, lift, wind shear. Supercells also need strong, veering shear.'),
 ('Stability','Dry parcels cool 9.8 °C per km; saturated parcels cool about 6 °C per km. If the environment cools faster than the parcel, the air is unstable.'),
 ('Satellite','Visible: daytime only, shows cloud thickness. Infrared: colder = higher = stronger storm tops. Water vapor: shows moisture and jet-level features, day and night.'),
 ('Radar products','Base reflectivity: precipitation intensity (dBZ; +10 dBZ is 10× the returned power). Base velocity: motion toward (green) or away (red) from the radar. Inbound beside outbound = rotation. Correlation coefficient: high (near 1) = uniform rain; a low patch inside a hook = debris. Storm-relative motion removes the storm’s own movement.'),
 ('Tornado signs','Hook echo, tornadic vortex signature, debris ball. Bow echo = line of damaging straight-line winds. Peak season spring, peak time late afternoon and evening, Plains and Southeast.'),
 ('Scales','EF (after Feb 1, 2007; F before): EF0 65–85, EF1 86–110, EF2 111–135, EF3 136–165, EF4 166–200, EF5 over 200 mph. Saffir-Simpson: Cat 1 74–95, 2 96–110, 3 111–129, 4 130–156, 5 157+ mph.'),
 ('Hurricane life cycle','Invest → tropical depression (under 39 mph) → tropical storm (39–73) → hurricane (74+) → major hurricane (Cat 3+). Atlantic season June 1 to Nov 30, peak around mid-September. Strongest winds in the right-front quadrant. Shear and dry or cold air weaken them. Storm surge grows with wind speed, storm size, a shallow sloping shelf and landfall at high tide. El Niño raises Atlantic shear (fewer hurricanes).'),
 ('Thunderstorms','Life cycle: cumulus, mature, dissipating. Types: single cell, multicell, supercell (rotating updraft), MCC (large round cluster). Severe: hail 1 in or more, winds 58 mph or more, or a tornado.'),
 ('Lightning','Ice and graupel collide, charge separates, usually positive at the top and negative at the base. Types: cloud-to-ground, intracloud, cloud-to-cloud. Flash-to-bang: 3 s per km.'),
 ('Winds','Downburst: concentrated sinking air; microburst under 4 km wide. Gust front: leading edge of outflow. Squall line: line of storms. Derecho: long-lived swath of damaging straight-line wind (about 400 km or more). Straight-line damage points one way; tornado damage swirls.'),
 ('Precipitation','Collision-coalescence (warm rain), Bergeron (ice crystals grow at the expense of supercooled drops), riming, aggregation. Freezing rain: shallow sub-freezing layer at the ground. Sleet: deep cold layer. Hail size: pea ¼ in, quarter 1 in, golf ball 1¾, baseball 2¾, softball 4 in.'),
 ('Winter','Blizzard: wind 35 mph or more, visibility under ¼ mile, for 3 hours or more. Lake-effect snow: cold air over warmer lakes (about 13 °C difference). Nor’easter: strong coastal low. Ice storm: heavy freezing-rain ice, 0.25 in or more.'),
 ('Fronts and air masses','Cold front: sharp, fast, storms. Warm front: gentle, widespread rain. Occluded: cold front overtakes warm. Atmospheric river: a long, narrow band of moisture (West Coast floods). Dryline: moist-dry boundary where Plains storms start.'),
 ('Maps','METAR 27015G25KT = from 270° at 15 kt gusting 25. Wind barbs: half 5 kt, full 10 kt, flag 50 kt. Wind direction is where it comes FROM. Veering = clockwise with height. Hodograph: a plot of the wind vector at each height; a curved line means strong turning shear.'),
 ('Drought, heat','Types: meteorological, agricultural, hydrological, socioeconomic. Heat waves sit under strong upper ridges: sinking air warms by compression and skies stay clear.'),
 ('Safety','Watch: conditions favourable. Warning: happening or imminent, act now. Use NWS/weather.gov, NOAA Weather Radio, phone emergency alerts and local officials. Flood depth: 6 in knocks you down, 12 in floats a car.'),
 ('Quick formulas %s'%SN,'Cloud base (LCL) ≈ 125 m per °C of (temperature − dew point). CAPE: max updraft ≈ √(2·CAPE). Negative lifted index = unstable. High CAPE with a strong cap (CIN) needs lift to get going.')]
MET_KNOW=T(MET_ROWS)
MET_TRAPS=UL(['Mixing up watch and warning, or veering and backing.','Reading wind direction as where the wind goes.','Radar range = c·t/2 (the pulse goes out and back).','Sleet versus freezing rain: check which layer is below freezing.','Calling every severe-wind event a tornado: straight-line damage lines up.'])
MET_CHECK='<ol><li>Radar shows 20 kt inbound next to 40 kt outbound. Rotational velocity?</li><li>A 140 mph tornado. EF rating?</li><li>Thunder 15 s after the flash. Distance?</li><li>METAR wind 18025G35KT. Direction and gust?</li></ol><p><b>Answers:</b> 1) (40 + 20)/2 = 30 kt. 2) EF3. 3) 5 km. 4) From the south (180°), gusting 35 kt.</p>'
MET_BINDER=UL(['Tab 1: U.S. map with state names (print one; it is required).','Tab 2: observation tools, satellite and radar products.','Tab 3: station models, METAR, hodographs, Stüve diagrams.','Tab 4: ingredients, fronts, air masses, jets.','Tab 5: thunderstorms, lightning, winds, tornadoes.','Tab 6: hurricanes, winter storms, precipitation.','Tab 7: drought and heat, hazards, safety, past case studies (2022–2027).','Everything on the rings, nothing loose, sheet protectors allowed.'])

# ---------------- HOVERCRAFT B ----------------
HV_RULES=UL([
 '<b>What it is:</b> a vehicle you built, floating on air, that carries nickels down a 185 cm timed section of a 45 cm wide track and tries to take as close to the Target Time as possible. Team of up to 2, about 10 minutes.',
 '<b>Impound:</b> bring one vehicle, spare parts and the notes you need. Batteries are stored separately and shown to the supervisor. No more papers or notes after impound. Tools and two Class III calculators do not need impound.',
 '<b>Eye protection:</b> Category B goggles while you set up and run.',
 '<b>Size:</b> fits in a 40 × 40 × 40 cm box while floating. A wooden dowel at least ¼ inch thick stands within 3 cm of the front, at least 20 cm above the track, and must be the first part to break the timing beam.',
 '<b>Parts:</b> batteries, wires, mechanical switches, relays, resistors (including potentiometers), capacitors and up to two motors. No integrated circuits, no lasers. Lift and thrust must come from air pressure.',
 '<b>Batteries:</b> store-bought, original labels showing, no lithium or lead. Voltage between any two points at most 12.0 V by the labels.',
 '<b>Safety:</b> shields so a 3/8 inch dowel cannot touch any fan or impeller, and an accessible manual switch for every motor. If you fail this you only get participation points.',
 '<b>Questions:</b> be ready to explain your design and how you built it.'])
HV_RUN=UL([
 '<b>Time:</b> 8 minutes in total for repairs and runs. It ends after two runs (complete or incomplete) or when time runs out. No practice runs.',
 '<b>Target Time:</b> given at the start, between 6 and 18 seconds (1.0 s steps at regionals, 0.5 s at states and nationals), the same for every team.',
 '<b>Load:</b> you choose nickels for each run from the supervisor’s set: 4 full rolls (40 nickels, about 200 g each), 1 half roll and 20 loose nickels (about 5 g each). No opening or taping them.',
 '<b>Launch:</b> place the vehicle behind the start line, start the motors, hands off, say “3, 2, 1, launch”. The supervisor removes the block. Timing runs from the dowel crossing the start to the finish line.',
 '<b>Do not touch</b> the vehicle after launch until told. If you do, the run counts with zero points.',
 '<b>Incomplete run:</b> the vehicle stops for 3 seconds before the finish, or the dowel does not cross the finish within twice the Target Time. You cannot declare a run incomplete yourself.',
 '<b>Falling parts or nickels:</b> one construction penalty per run, and fallen nickels do not count for mass.',
 '<b>Ramp:</b> optional 5 cm ramp. It halves the Distance Score and makes the Mass Score zero, and setting it up uses your 8 minutes.'])
HV_KNOW=T([
 ('Run Score','Distance Score (40) + Time Score (40) + Mass Score (20). Time Score = 40 × (1 − |t − TT| / TT). Being 10% off the Target Time costs 4 points. A complete run gets the full Distance Score.'),
 ('Penalties','Construction × 0.8, competition × 0.9, missed impound × 0.7. Be on time at impound.'),
 ('Relay timing','Hold time t = R_coil · C · ln(V_pull / V_drop). With 385 Ω, 187 µF, 7.67 V and 2.451 V this is about 82 ms. A bigger capacitor holds the relay longer.'),
 ('Power and energy','Battery energy (J) = V × I × t. Battery charge (mAh) = I × t ÷ 3.6. A fan at 4 A for 18 s uses 20 mAh.'),
 ('Series batteries','Voltage adds. Ten 1.2 V cells in series is 12.0 V, right at the limit. Count by the labels, not by a meter.'),
 ('Wiring','Long thin wires drop voltage (V = IR), so the fan gets less than the battery voltage at high current. Use a switch rated for the current.'),
 ('Skirt and level','A cracked or wrinkled skirt changes the run, so check it before every run. Keep the craft level and the track swept (dry sweep only).')],('Topic','What to know'))
HV_PLAN=UL(['Run 1: a safe, repeatable load and setting. Note the time against the Target Time.','Run 2: change ONE thing based on run 1 (load or delay), never two.','If run 1 was early, add delay or mass; if late, remove some.','Decide your nickel load before you step up, and remember that touching the vehicle early gives zero.'])
HV_CHECK='<ol><li>Target Time 12 s. Your run takes 13.2 s. Time Score?</li><li>Ten 1.2 V cells in series. Total label voltage?</li><li>A relay holds from 8 V down to 2 V through 400 Ω with 250 µF. Hold time?</li></ol><p><b>Answers:</b> 1) 40 × (1 − 1.2/12) = 36. 2) 12.0 V. 3) 0.1 × ln 4 ≈ 0.139 s.</p>'

CL_QC=[('n','6 Ω and 3 Ω are in parallel across 12 V. What is the total current (A)?',6,0.01,'Parallel: R = 18/9 = 2 Ω, so I = 12/2 = 6 A.'),
('m','A NAND gate has both inputs at 1. What is the output?',['0','1','It depends on the supply','Undefined'],'NAND is AND followed by NOT: AND(1,1) = 1, NOT makes 0.'),
('n','A 9 V supply, a 2 V LED and 20 mA. What series resistor (Ω)?',350,0.01,'R = (9 − 2)/0.02 = 350 Ω.'),
('m','Charges +2 µC and +4 µC, 3 cm apart. The force is…',['repulsive','attractive','zero','different on each charge'],'Like charges repel. The two forces are equal and opposite.'),
('n','Hands-on: a known 1000 Ω resistor in series with a mystery resistor. The meter reads 3 V across the known one and 9 V across both. Mystery resistor (Ω)?',2000,0.01,'Mystery voltage = 6 V, so R = 1000 × 6/3 = 2000 Ω.'),
('m','Which single gate type can build every other gate?',['NAND','AND','XOR','OR'],'NAND (and NOR) are universal.'),
('n','Add the binary numbers 1011 and 0110. Give the sum in decimal.',17,0,'11 + 6 = 17 (binary 10001).'),
('m','To measure current with a multimeter, you connect it…',['in series, red lead in the A jack','in parallel across the part','across the battery on the volts setting','beside the wire'],'The current must flow through the meter, so break the circuit and insert it.'),
('n','A 1200 W heater runs on 120 V. Current (A)?',10,0.01,'I = P/V = 1200/120 = 10 A. A 15 A breaker suits it.'),
('m','Which expression equals NOT(A AND B)?',['(NOT A) OR (NOT B)','(NOT A) AND (NOT B)','A OR B','A XOR B'],'De Morgan: break the bar and change the operator.')]
MET_QC=[('n','Radar shows 20 kt inbound next to 40 kt outbound. Rotational velocity (kt)?',30,0.01,'Vrot = (40 + 20)/2 = 30 kt.'),
('m','A 140 mph tornado is rated…',['EF3','EF2','EF4','EF1'],'EF3 is 136–165 mph.'),
('n','Thunder arrives 15 s after the flash. Distance (km)?',5,0.02,'3 seconds per km, so 15/3 = 5 km.'),
('m','METAR wind 18025G35KT means…',['from the south at 25 kt, gusting 35','toward the south at 25 kt','from 25° at 180 kt','from the south at 35 kt, gusting 25'],'180° is south; 25 kt steady; G35 means gusts to 35 kt.'),
('m','A small low-correlation-coefficient patch inside a hook echo most likely shows…',['debris lofted by a tornado','uniform heavy rain','clear air','a second storm'],'Mixed debris shapes lower the correlation coefficient.'),
('n','A storm cell moved 30 km in 45 minutes. Speed (km/h)?',40,0.01,'30 ÷ 0.75 h = 40 km/h.'),
('m','On infrared satellite imagery, bright white cloud tops mean…',['very cold, high, strong storm tops','clear sky','warm low cloud','fog'],'IR measures temperature: colder means higher.'),
('m','At a Meteorology station, the binder rule is…',['nothing may be removed from the binder','you may take pages out','you may bring loose pages','binders are not allowed'],'Everything stays attached on the rings if the event uses stations.'),
('n','A 52 kt gust is reported. Miles per hour (1 kt = 1.15 mph)?',59.8,0.02,'52 × 1.15 = 59.8 mph, above the 58 mph severe limit.'),
('m','El Niño usually has what effect on the Atlantic hurricane season?',['more shear, fewer hurricanes','more hurricanes','no effect','only more waterspouts'],'Higher shear tears storms apart.')]
HV_QC=[('n','Target Time 12 s. Your run takes 13.2 s. Time Score (out of 40)?',36,0.01,'40 × (1 − 1.2/12) = 36.'),
('n','Ten 1.2 V cells in series. Total label voltage (V)?',12,0.01,'10 × 1.2 = 12.0 V, exactly the limit.'),
('n','A relay holds from 8 V down to 2 V through 400 Ω with 250 µF. Hold time (s)?',0.139,0.02,'t = 0.1 × ln 4 ≈ 0.139 s.'),
('m','Which part must break the timing beam first?',['the wooden dowel','the skirt','the fan guard','the battery'],'The dowel at least 20 cm high, within 3 cm of the front.'),
('m','An incomplete run happens when…',['it stops for 3 s, or the dowel misses the finish within 2 × TT','you tell the supervisor it went wrong','it touches a rail once','the nickels are loose'],'You cannot declare a run incomplete yourself.'),
('m','You touch the vehicle after launch before being told. What happens?',['the run counts with zero points','a 0.9 penalty only','nothing','you get a re-run'],'Interference gives DS, TS and MS of 0.'),
('n','A fan draws 4 A for an 18 s run. Battery charge used (mAh)?',20,0.02,'4 × 18 = 72 C; 72 ÷ 3.6 = 20 mAh.'),
('m','The optional ramp does what to your score?',['halves Distance Score and zeroes Mass Score','adds 10 points','does nothing','doubles Time Score'],'Use it only if you cannot clear the track without it.')]

DAY_ALL=['Arrive for impound at 7:30 am; events start at 8:10 am.','Check your event times and rooms the moment you arrive.','Water, snacks and a warm layer.','Know your partner’s phone number and the meeting spot.']
DAY_CL=['Pencils and two Class III calculators','Paper notes (loose pages are fine): formulas, truth tables, history cheat','Basic multimeter (only if the supervisor allows it)','Practise one mystery-resistor and one LED task the night before']
DAY_MET=['One three-ring binder, everything on the rings','U.S. map with state names (required)','Tabs: observations, maps and METAR, ingredients, storms, hurricanes, winter, safety','Two Class II calculators and pencils']
DAY_HV=['Hovercraft with batteries stored separately','Spare skirt, tape, spare parts, tools','Category B goggles','Notes you need, impounded with the vehicle (none can be added later)','Two Class III calculators','Plan for run 1 and run 2 written down']
DAY=UL(['Impound opens 7:30 am, events start 8:10 am, awards about 5:00 pm. Check your event times the moment you arrive.',
 'Hovercraft: vehicle, spare skirt and tape, batteries (stored separately), tools, goggles, calculators, notes you need (nothing added after impound).',
 'Circuit Lab: pencils, two Class III calculators, paper notes (loose pages are fine), a basic multimeter if allowed.',
 'Meteorology: one three-ring binder with the U.S. map, two Class II calculators, pencils.',
 'Water and snacks. If an item is stuck, mark it, move on and come back.'])

# ---------------- LESSONS FROM A REAL PAST TEST (Monta Vista Invitational, Nov 2025; Circuit Lab B and Meteorology B) ----------------
PAST_CL=(UL([
 '<b>Style:</b> about 40 short items (2 pts each), then 8 free-response items (10–15 pts each). Roughly a third is history, symbols, safety and vocabulary, so quick facts earn easy points.',
 '<b>Safety facts asked:</b> a common home lighting or outlet fuse is 15 A. Above about 75 mA, current can cause ventricular fibrillation. Tetany is muscles locked contracted by low-frequency AC. Arc flash comes from a low-impedance fault that bypasses normal resistance and lets a huge current arc. Ground fault means a conducting path to ground.',
 '<b>Names to know:</b> Ørsted saw a compass needle deflect near a current. Faraday proposed the electric field. Volta built the first electrochemical cell (hydrogen bubbles raised its internal resistance). Ohm was criticised in Germany because many believed truth could come from reasoning alone, not experiment.',
 '<b>Semiconductors:</b> the n side has free electrons (donors make n-type). A red LED drops about 1.7–2.2 V. Blue LEDs use InGaN. A photodiode turns light into current (the reverse of an LED). A rectifier changes AC to DC. Meissner effect: a superconductor expels magnetic fields.',
 '<b>Free response that appeared:</b> a bridge circuit with a 0 V meter reading (balanced: R1/R2 = R3/Rx, so 100/150 = 200/Rx gives 300 Ω); a diode that conducts only when its anode is higher than its cathode (set one node as 0 V and compare); a multimeter reading in a divider; and short explanations (eddy currents slow a falling magnet because they make a field that opposes the motion).',
 '<b>Scoring tip:</b> write the reason in one sentence per point. A 10-point explanation is usually split into 2–3 marks.']) +
 '<div class="note warn"><b>Skip for 2027 Circuit Lab.</b> That test also had capacitor charge, dielectrics, transformers, dipole torque and the Hall effect. The 2027 rules leave these out, so spend your last hours on the list above.</div>')
CL_PAST_QC=[('n','A 12 V battery drives a 50 Ω resistor for 8.0 s. Energy delivered (J)?',23.04,0.02,'P = V²/R = 144/50 = 2.88 W, so E = 2.88 × 8 = 23.04 J (about 23 J).'),
('n','A bridge is balanced (meter reads 0 V). R1 = 100 Ω, R2 = 150 Ω, R3 = 200 Ω. Find Rx (Ω) using R1/R2 = R3/Rx.',300,0.01,'Rx = R3 × R2 / R1 = 200 × 150 / 100 = 300 Ω.'),
('m','What does a rectifier do?',['changes AC to DC','changes DC to AC','raises a voltage','stores charge'],'A diode-based rectifier lets current pass one way only.'),
('m','Which part turns light into electric current (the opposite of an LED)?',['photodiode','rectifier','rheostat','relay'],'A photodiode generates current when light hits the junction.'),
('m','Current above about 75 mA through the body can cause…',['ventricular fibrillation','a mild tingle','nothing','a static shock'],'It stops the heart beating in a coordinated way.'),
('m','The n side of a p-n junction holds mostly…',['free-moving electrons','free-moving protons','holes','nothing'],'n-type has extra electrons; p-type has holes.')]
PAST_MET=(UL([
 '<b>Style:</b> 100 one-point multiple-choice items (many are images: maps, radar, station models, hodographs, a skew-T), then about 40 short free-response items. At least half is reading data, so practise on real charts.',
 '<b>Fast facts asked:</b> ozone is in the stratosphere. Temperature falls with height in the troposphere and mesosphere. Latent heat is released when vapour condenses. Clouds reflect the most sunlight. Earth is closest to the Sun (perihelion) in early January. Seasonal swing is largest at high latitude and smallest at the equator. The Coriolis force changes direction, not speed, and comes from Earth’s rotation.',
 '<b>Fog:</b> radiation fog likes long nights, a shallow moist layer and a light breeze. Advection fog is warm, moist air moving over a cold surface (West Coast, Gulf coast). Lake-effect snow needs cold air over warmer water.',
 '<b>Air masses and fronts:</b> mP is maritime polar (cold, over oceans). Cold fronts undercut warm air. Warm-front clouds in order: cirrus, cirrostratus, altostratus, nimbostratus. A cold-front line shows on a map as a sharp temperature drop and pressure rise after it passes.',
 '<b>Winds:</b> sea breeze blows sea to land by day, land breeze the reverse at night. Mountain breeze flows downslope at night, valley breeze upslope by day. Katabatic is downslope, anabatic upslope. Santa Ana winds are warm, dry, easterly or north-easterly, driven by high pressure over the Great Basin. Chinooks are warm, dry, downslope, on the lee side of mountains. The Doldrums are weak winds at the equator. Jet streams shift south in winter.',
 '<b>Warnings:</b> a hurricane watch means hurricane conditions are possible within 48 hours. A blizzard warning needs wind of 35 mph or more and visibility under ¼ mile for 3 hours or more. Gale is a Beaufort-scale term (34–40 kt).',
 '<b>Radar and storms:</b> if the motion is perpendicular to the beam, radial velocity is zero. A curved, clockwise-turning hodograph points to a supercell, a nearly straight one to multicell storms. A dry microburst shows virga (rain that evaporates before landing). A heat dome is a strong high-pressure ridge, not low pressure.',
 '<b>METAR decoding:</b> VIS 1/2SM FG means half a mile of fog. VFR needs at least 3 SM visibility and a 1000 ft ceiling, so that is not VFR. VV003 means vertical visibility 300 ft (sky obscured). A2980 means 29.80 inHg. +RA is heavy rain, BR is mist, BKN015 is broken clouds at 1,500 ft, OVC030 is overcast at 3,000 ft. 12/11 is temperature 12 °C and dew point 11 °C.',
 '<b>Skew-T reading:</b> a warm nose (temperature above freezing) between about 900 and 800 mb melts snow. If a deep cold layer sits below it, drops refreeze into ice pellets (sleet). If that cold layer is thin or warmer, you get freezing rain. When temperature and dew point lines nearly touch, the air is saturated, so expect cloud and precipitation.',
 '<b>Instruments:</b> sling psychrometer (wet and dry bulb, gives humidity; wet bulb = wet cloth on the bulb), anemometer and wind vane, pyranometer (sunlight in W/m²), precipitation gauge, snow pillow, instrument shelter, ceilometer (cloud base), rawinsonde (weather balloon for upper-air charts). Psychrometric chart example: 75 °F dry bulb at 40% humidity gives a wet bulb near 63 °F.',
 '<b>Storm clouds:</b> a wall cloud is a lowering under a supercell updraft that signals rotation. A shelf cloud is a long, wedge-shaped cloud on the leading edge of outflow. Scud is harmless ragged low cloud under a cumulonimbus. Virga is the streak of rain that evaporates.',
 '<b>Worked numbers:</b> energy to boil water = m × c × ΔT + m × Lv, with c = 4.2 J/g·°C and Lv = 2260 J/g. Warm air holds more vapour, and so does lower pressure. Vapour (18 g/mol) is lighter than N₂ (28) or O₂ (32), which helps moist air rise.']))
MET_PAST_QC=[('n','Energy to heat 0.5 kg of water from 20 °C to 100 °C and then boil it all (kJ)? Use c = 4.2 J/g·°C and Lv = 2260 J/g.',1298,0.02,'Heat: 500 × 4.2 × 80 = 168 kJ. Boil: 500 × 2.26 = 1130 kJ. Total about 1298 kJ.'),
('n','A METAR shows altimeter A2980. What setting in inHg?',29.8,0.005,'A2980 means 29.80 inHg.'),
('m','Which warning fits snow with ¼ mile visibility and sustained 45 mph winds?',['Blizzard warning','Winter weather advisory','Freeze warning','Freeze watch'],'Blizzard: 35 mph or more and under ¼ mile visibility for 3 hours.'),
('m','Warm, moist air over a cold surface makes…',['advection fog','radiation fog','lake-effect snow','a dry line'],'That is advection fog, common on the West and Gulf coasts.'),
('m','A skew-T shows a warm nose aloft and a deep sub-freezing layer near the ground. Surface precipitation is…',['ice pellets (sleet)','freezing rain','rain','snow'],'Snow melts in the warm nose, then refreezes in the deep cold layer.'),
('m','Radar target moving perpendicular to the beam shows a radial velocity of…',['zero','the full speed','double the speed','undefined'],'Doppler only sees motion toward or away from the radar.'),
('m','Which pair is a wall cloud versus a shelf cloud?',['wall: rotating lowering under a supercell; shelf: outflow wedge on the leading edge','wall: outflow; shelf: rotation','both mean rotation','both are harmless'],'The wall cloud is the rotation sign.'),
('m','An airmass labelled mP is…',['maritime polar (cold, over the ocean)','mild and pleasant','moving poleward','mountain polar'],'First letter m is maritime, second P is polar.')]

CSS='''.cc .hero{display:grid;gap:14px;margin:6px 0 4px}.cc .ev3{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:14px 0 4px}.cc .evc{display:block;text-decoration:none;color:var(--tx);background:var(--card);border:1px solid var(--line);border-top:6px solid var(--a);border-radius:16px;padding:14px 16px;transition:transform .18s ease,box-shadow .18s ease}.cc .evc:hover,.cc .evc:focus-visible{transform:translateY(-3px);box-shadow:0 10px 26px rgba(0,0,0,.14)}.cc .evc b{display:block;font-size:1.15rem}.cc .evc span{color:var(--mut)}
.cc .c1{--a:#b45309}.cc .c2{--a:#1d4ed8}.cc .c3{--a:#15803d}.cc .evh{display:flex;align-items:center;gap:12px;border-left:8px solid var(--a);padding:6px 0 6px 14px;margin:44px 0 10px}.cc .evh h2{margin:0}.cc .evh p{margin:2px 0 0;color:var(--mut)}
.cc details.acc{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:10px 0;overflow:hidden}.cc details.acc>summary{cursor:pointer;list-style:none;padding:12px 16px;font-weight:800;display:flex;justify-content:space-between;align-items:center;gap:10px}.cc details.acc>summary::-webkit-details-marker{display:none}.cc details.acc>summary::after{content:"+";font-size:1.3rem;line-height:1;color:var(--a,var(--pri));transition:transform .2s}.cc details.acc[open]>summary::after{transform:rotate(45deg)}.cc details.acc>summary:focus-visible{outline:3px solid var(--pri);outline-offset:-3px}.cc .accb{padding:2px 16px 14px;border-top:1px solid var(--line)}
.cc .bd{display:inline-block;font-size:.72rem;font-weight:800;letter-spacing:.02em;padding:2px 8px;border-radius:99px;color:#fff;margin-left:4px;vertical-align:middle;white-space:nowrap}.cc .bd.on{background:#166534}.cc .bd.sn{background:#92400e}.cc .bd.no{background:#991b1b}
.cc .quick{border:2px dashed var(--a,var(--pri));border-radius:14px;padding:4px 16px 8px;margin:12px 0}.cc .tbl td:first-child{font-weight:700;white-space:normal;min-width:130px}.cc .actions{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}.cc .btn{display:inline-block;padding:10px 16px;border-radius:12px;font-weight:800;text-decoration:none;background:var(--pri);color:#fff;border:2px solid var(--pri);cursor:pointer;font:inherit;font-weight:800}.cc .btn.alt{background:transparent;color:var(--pri)}
@media(prefers-reduced-motion:reduce){.cc .evc,.cc details.acc>summary::after{transition:none}}
.sheet{max-width:820px;margin:0 auto 26px;padding:22px 26px;border:1px solid var(--line);border-radius:14px;background:var(--card)}.sheet h2{margin:0 0 4px;font-size:1.5rem}.sheet h3{margin:14px 0 4px}.sheet .tag{font-size:.9rem;color:var(--mut)}.sheet table{font-size:.88rem;min-width:0}.sheet li,.sheet td,.sheet p{line-height:1.4}
@media print{@page{size:letter;margin:.5in .5in .5in .9in}header,footer,.crumbs,.noprint,.toc,#skip,.skip,nav[aria-label=Breadcrumb]{display:none!important}body{background:#fff!important;color:#18202b!important;font-size:10.5pt}.sheet{border:0;border-radius:0;padding:0;margin:0;max-width:none;background:#fff;break-after:page;page-break-after:always}.sheet:last-of-type{break-after:auto;page-break-after:auto}.sheet table{width:100%;font-size:9pt}.sheet th,.sheet td{border:1px solid #444!important;padding:3px 5px!important;color:#18202b!important;background:#fff!important}.sheet h2{font-size:15pt}.sheet h3{font-size:11pt}.bd{border:1px solid #18202b;background:#fff!important;color:#18202b!important}a{color:#000;text-decoration:none}tr,li{break-inside:avoid}}
'''

def _ev(cls,eid,title,sub,blocks):
    return '<section id="%s" class="%s"><div class="evh"><div><h2>%s</h2><p>%s</p></div></div>%s</section>'%(eid,cls,title,sub,''.join(blocks))

BODY='''<div class="wrap hc cc"><h1>Crash course: Circuit Lab, Meteorology, Hovercraft</h1>
<p class="lead">Written from the 2027 Division B rules for the Mira Loma Invitational, Saturday 5 December 2026. The tournament says it follows the 2027 national rules, so confirm anything unusual with your event supervisor.</p>
<div class="actions noprint"><a class="btn" href="/guides/crash-course/binder/">Binder sheets to print</a><a class="btn alt" href="/guides/crash-course/binder.pdf">Download the PDF</a><a class="btn alt" href="/guides/hovercraft/">Hovercraft calculators</a><a class="btn alt" href="/guides/crash-course/deep-dive/">Deep-dive sheets (29 pages)</a></div>
<div class="ev3"><a class="evc c1" href="#circuit"><b>Circuit Lab</b><span>Written + hands-on. Notes on paper, any size.</span></a><a class="evc c2" href="#met"><b>Meteorology</b><span>Maps and data. One three-ring binder.</span></a><a class="evc c3" href="#hover"><b>Hovercraft</b><span>Impound. 8 minutes, two runs.</span></a></div>
<nav class="toc" aria-label="On this page"><a href="#circuit">Circuit Lab</a><a href="#met">Meteorology</a><a href="#hover">Hovercraft</a><a href="#day">Saturday checklist</a></nav>
<div class="note"><b>How to use it.</b> Read the simplified rules first, then the formula tables, then do the quick check. Badges: <span class="bd on">On the test</span> <span class="bd sn">States/Nationals only</span> <span class="bd no">Not tested</span>. Practise in the <a href="/app/">trainers</a>.</div>
'''+_ev('c1','circuit','Circuit Lab B','Written test (50–75%) and hands-on stations (25–50%)',[D('Simplified rules',CL_RULES),D('What the written test covers',CL_TOPICS),D('Know cold (all on the test)',CL_KNOW),D('Hands-on stations: how to win them',CL_HANDS),D('What a real past test asked (Circuit Lab)',PAST_CL+'<div class="quick"><h3>Quick check from that test</h3>'+QC(CL_PAST_QC,'clp')+'</div>',False),D('Traps and a quick check','<h3>Traps</h3>'+CL_TRAPS+'<div class="quick"><h3>Quick check</h3><p>Type an answer or tap one. You see the explanation straight away.</p>'+QC(CL_QC,'cl')+'</div>'),'<div class="note warn"><b>Capacitors and coils.</b> The 2027 rules leave out capacitance and inductance for Circuit Lab, so skip them for that event. They matter only inside your hovercraft (relay timing).</div>'])+_ev('c2','met','Meteorology B: severe weather and storms','Maps, data and images. Binder only.',[D('Simplified rules',MET_RULES),D('What is covered',MET_TOPICS),D('Know cold',MET_KNOW),D('Binder tabs to make',MET_BINDER,False),D('What a real past test asked (Meteorology)',PAST_MET+'<div class="quick"><h3>Quick check from that test</h3>'+QC(MET_PAST_QC,'metp')+'</div>',False),D('Traps and a quick check','<h3>Traps</h3>'+MET_TRAPS+'<div class="quick"><h3>Quick check</h3>'+QC(MET_QC,'met')+'</div>')])+_ev('c3','hover','Hovercraft B','Built before the day. Impound required.',[D('Simplified rules',HV_RULES),D('The run: step by step',HV_RUN),D('Score and numbers',HV_KNOW),D('Run plan and a quick check','<h3>Run plan</h3>'+HV_PLAN+'<div class="quick"><h3>Quick check</h3>'+QC(HV_QC,'hv')+'</div>')])+'''<section id="day"><div class="evh"><div><h2>Saturday checklists</h2><p>Tick items as you pack. Ticks are saved on this device only.</p></div></div><h3>Everyone</h3>'''+CHK('all',DAY_ALL)+'''<h3>Circuit Lab bag</h3>'''+CHK('cl',DAY_CL)+'''<h3>Meteorology binder</h3>'''+CHK('met',DAY_MET)+'''<h3>Hovercraft box</h3>'''+CHK('hv',DAY_HV)+'''<p>This is a study aid, not an official rules document. Rules questions go to the event supervisor or the tournament director.</p></section></div>'''

def _sheet(title,tag,parts):return '<article class="sheet"><h2>%s</h2><p class="tag">%s</p>%s</article>'%(title,tag,''.join(parts))
BINDER_PLACEHOLDER=0
BINDER='''<div class="wrap hc cc"><h1 class="noprint">Binder sheets</h1>
<div class="actions noprint"><button class="btn" id="pr" type="button">Print these sheets</button><a class="btn alt" href="/guides/crash-course/binder.pdf">Download as PDF</a><a class="btn alt" href="/guides/crash-course/">Back to the crash course</a></div>
<p class="noprint">Ten pages, one topic per page, with extra room on the left edge for a three-hole punch. Print on letter paper. Meteorology needs a three-ring binder with everything on the rings. Circuit Lab notes can be loose pages. Hovercraft notes must be impounded with the vehicle.</p>
'''+_sheet('Circuit Lab B: rules in brief','2027 Division B. Team of 2, about 50 minutes. Calculator: Class III.',[CL_RULES,'<h3>Written test topics</h3>',CL_TOPICS])\
+_sheet('Circuit Lab B: formulas','Everything here is on the test (Kirchhoff is States/Nationals).',[CL_KNOW])\
+_sheet('Circuit Lab B: hands-on stations','Likely tasks and how to do them.',[CL_HANDS,'<h3>Traps</h3>',CL_TRAPS])\
+_sheet('Meteorology B: rules in brief','2027 Severe Weather & Storms. One three-ring binder. Class II calculators.',[MET_RULES,'<h3>Binder tabs</h3>',MET_BINDER])\
+_sheet('Meteorology B: topics covered','At least half the questions use maps, graphs, images or tables.',[MET_TOPICS])\
+_sheet('Meteorology B: know cold (1 of 2)','Ingredients, satellite, radar, scales, hurricanes.',[T(MET_ROWS[:8])])\
+_sheet('Meteorology B: know cold (2 of 2)','Storms, precipitation, winter, maps, safety.',[T(MET_ROWS[8:]),'<h3>Traps</h3>',MET_TRAPS])\
+_sheet('Hovercraft B: rules in brief','2027 Division B. Team of 2, about 10 minutes, impound required.',[HV_RULES])\
+_sheet('Hovercraft B: the run and the score','Eight minutes, two runs, no practice.',[HV_RUN,HV_KNOW,'<h3>Run plan</h3>',HV_PLAN])\
+_sheet('Saturday checklists','Tick them off.',['<h3>Everyone</h3>',UL(['☐ '+x for x in DAY_ALL]),'<h3>Circuit Lab bag</h3>',UL(['☐ '+x for x in DAY_CL]),'<h3>Meteorology binder</h3>',UL(['☐ '+x for x in DAY_MET]),'<h3>Hovercraft box</h3>',UL(['☐ '+x for x in DAY_HV])])+'</div>'
JS_PRINT='''document.addEventListener('DOMContentLoaded',function(){var b=document.getElementById('pr');if(b)b.addEventListener('click',function(){window.print()})});'''

JS_CC='''(function(){
function ok(el,good,msg){var f=el.querySelector('.fb');f.textContent=(good?'\u2714 Correct. ':'\u2716 Not quite. ')+msg;f.className='fb '+(good?'good':'bad');el.setAttribute('data-done',good?'1':'0');sum(el)}
function sum(el){var q=el.closest('.qs');if(!q)return;var all=q.querySelectorAll('.qc'),g=0;for(var i=0;i<all.length;i++)if(all[i].getAttribute('data-done')==='1')g++;q.querySelector('.qsum').textContent=g+' of '+all.length+' correct'}
function init(){
var qcs=document.querySelectorAll('.qc');
for(var i=0;i<qcs.length;i++)(function(el){
 var e=el.getAttribute('data-e')||'';
 if(el.getAttribute('data-k')==='n'){var inp=el.querySelector('input'),b=el.querySelector('button');
  function go(){var v=parseFloat(String(inp.value).replace(',','.'));if(isNaN(v)){var f=el.querySelector('.fb');f.textContent='Type a number first.';f.className='fb';return}
   var a=parseFloat(el.getAttribute('data-a')),t=parseFloat(el.getAttribute('data-t'));var good=Math.abs(v-a)<=Math.max(Math.abs(a)*t,1e-9);ok(el,good,e)}
  b.addEventListener('click',go);inp.addEventListener('keydown',function(ev){if(ev.key==='Enter')go()})}
 else{var box=el.querySelector('.opts'),bs=[].slice.call(box.children);for(var k=bs.length-1;k>0;k--){var j=Math.floor(Math.random()*(k+1));var t2=bs[k];bs[k]=bs[j];bs[j]=t2}
  bs.forEach(function(x){box.appendChild(x);x.addEventListener('click',function(){var good=x.hasAttribute('data-ok');bs.forEach(function(y){y.disabled=true;if(y.hasAttribute('data-ok'))y.classList.add('right')});if(!good)x.classList.add('wrong');ok(el,good,e)})})}
})(qcs[i]);
var cls=document.querySelectorAll('.cl');
for(var c=0;c<cls.length;c++)(function(el){var id='cc-chk-'+el.getAttribute('data-cid'),boxes=el.querySelectorAll('input[type=checkbox]'),st={};
 try{st=JSON.parse(localStorage.getItem(id)||'{}')}catch(x){st={}}
 function prog(){var n=0;for(var i=0;i<boxes.length;i++)if(boxes[i].checked)n++;el.querySelector('.prog').textContent=n+' of '+boxes.length+' packed'+(n===boxes.length?' \u2714 All done':'')}
 for(var i=0;i<boxes.length;i++)(function(b){b.checked=!!st[b.getAttribute('data-i')];b.addEventListener('change',function(){st[b.getAttribute('data-i')]=b.checked?1:0;try{localStorage.setItem(id,JSON.stringify(st))}catch(x){}prog()})})(boxes[i]);
 el.querySelector('.clr').addEventListener('click',function(){for(var i=0;i<boxes.length;i++)boxes[i].checked=false;st={};try{localStorage.removeItem(id)}catch(x){}prog()});prog()})(cls[c]);
var pr=document.getElementById('pr');if(pr)pr.addEventListener('click',function(){window.print()})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();'''
JS=JS_CC
CSS+='''.cc .qc{border-top:1px solid var(--line);padding:10px 0}.cc .qc:first-of-type{border-top:0}.cc .qc input[type=text]{padding:9px 12px;border:2px solid var(--line);border-radius:10px;font:inherit;width:9rem;background:var(--bg);color:var(--tx)}.cc .qc input:focus-visible,.cc .opt:focus-visible,.cc .cl input:focus-visible,.cc .btn:focus-visible{outline:3px solid var(--pri);outline-offset:2px}.cc .sr{position:absolute;left:-9999px}.cc .btn.sm{padding:7px 12px;font-size:.92rem}.cc .opts{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px}.cc .opt{text-align:left;padding:10px 12px;border:2px solid var(--line);border-radius:12px;background:var(--card);color:var(--tx);font:inherit;cursor:pointer}.cc .opt:hover:not(:disabled){border-color:var(--pri)}.cc .opt.right{border-color:#166534;background:rgba(22,101,52,.14)}.cc .opt.wrong{border-color:#991b1b;background:rgba(153,27,27,.14)}.cc .opt:disabled{cursor:default;color:var(--tx)}.cc .fb{margin:6px 0 0;font-weight:700;min-height:1.2em}.cc .fb.good{color:#166534}.cc .fb.bad{color:#991b1b}.cc .qsum{font-weight:800;color:var(--mut)}
.cc .cl{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:6px 14px 12px;margin:8px 0}.cc .cll{list-style:none;padding:0;margin:6px 0 10px}.cc .cll li{padding:6px 0;border-top:1px solid var(--line)}.cc .cll li:first-child{border-top:0}.cc .cll label{display:flex;gap:10px;align-items:flex-start;cursor:pointer}.cc .cll input{width:22px;height:22px;margin-top:2px;flex:none}.cc .cl input:checked+span{text-decoration:line-through;color:var(--mut)}.cc .prog{font-weight:800;margin:8px 0 0}
@media(prefers-color-scheme:dark){.cc .fb.good{color:#86efac}.cc .fb.bad{color:#fca5a5}}
:root[data-theme=dark] .cc .fb.good{color:#86efac}:root[data-theme=dark] .cc .fb.bad{color:#fca5a5}
'''
