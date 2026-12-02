# -*- coding: utf-8 -*-
"""Crash course (Skyvolt) for Circuit Lab B, Meteorology B, Hovercraft B, written from the 2027 Division B rules.
Two pages: BODY (study page) and BINDER (print sheets for a binder). Static HTML, no inline script or style (CSP)."""
def T(rows,head=('Topic','What to know')):
    return '<div class="tbl"><table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>'%(head[0],head[1],''.join('<tr><td>%s</td><td>%s</td></tr>'%r for r in rows))
def UL(items):return '<ul>'+''.join('<li>%s</li>'%i for i in items)+'</ul>'
def D(title,inner,open_=True):return '<details class="acc"%s><summary>%s</summary><div class="accb">%s</div></details>'%(' open' if open_ else '',title,inner)
ON='<span class="bd on">On the test</span>';SN='<span class="bd sn">States/Nationals only</span>';NO='<span class="bd no">Not tested</span>'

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
DAY=UL(['Impound opens 7:30 am, events start 8:10 am, awards about 5:00 pm. Check your event times the moment you arrive.',
 'Hovercraft: vehicle, spare skirt and tape, batteries (stored separately), tools, goggles, calculators, notes you need (nothing added after impound).',
 'Circuit Lab: pencils, two Class III calculators, paper notes (loose pages are fine), a basic multimeter if allowed.',
 'Meteorology: one three-ring binder with the U.S. map, two Class II calculators, pencils.',
 'Water and snacks. If an item is stuck, mark it, move on and come back.'])

CSS='''.cc .hero{display:grid;gap:14px;margin:6px 0 4px}.cc .ev3{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:14px 0 4px}.cc .evc{display:block;text-decoration:none;color:var(--tx);background:var(--card);border:1px solid var(--line);border-top:6px solid var(--a);border-radius:16px;padding:14px 16px;transition:transform .18s ease,box-shadow .18s ease}.cc .evc:hover,.cc .evc:focus-visible{transform:translateY(-3px);box-shadow:0 10px 26px rgba(0,0,0,.14)}.cc .evc b{display:block;font-size:1.15rem}.cc .evc span{color:var(--mut)}
.cc .c1{--a:#b45309}.cc .c2{--a:#1d4ed8}.cc .c3{--a:#15803d}.cc .evh{display:flex;align-items:center;gap:12px;border-left:8px solid var(--a);padding:6px 0 6px 14px;margin:44px 0 10px}.cc .evh h2{margin:0}.cc .evh p{margin:2px 0 0;color:var(--mut)}
.cc details.acc{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:10px 0;overflow:hidden}.cc details.acc>summary{cursor:pointer;list-style:none;padding:12px 16px;font-weight:800;display:flex;justify-content:space-between;align-items:center;gap:10px}.cc details.acc>summary::-webkit-details-marker{display:none}.cc details.acc>summary::after{content:"+";font-size:1.3rem;line-height:1;color:var(--a,var(--pri));transition:transform .2s}.cc details.acc[open]>summary::after{transform:rotate(45deg)}.cc details.acc>summary:focus-visible{outline:3px solid var(--pri);outline-offset:-3px}.cc .accb{padding:2px 16px 14px;border-top:1px solid var(--line)}
.cc .bd{display:inline-block;font-size:.72rem;font-weight:800;letter-spacing:.02em;padding:2px 8px;border-radius:99px;color:#fff;margin-left:4px;vertical-align:middle;white-space:nowrap}.cc .bd.on{background:#166534}.cc .bd.sn{background:#92400e}.cc .bd.no{background:#991b1b}
.cc .quick{border:2px dashed var(--a,var(--pri));border-radius:14px;padding:4px 16px 8px;margin:12px 0}.cc .tbl td:first-child{font-weight:700;white-space:normal;min-width:130px}.cc .actions{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}.cc .btn{display:inline-block;padding:10px 16px;border-radius:12px;font-weight:800;text-decoration:none;background:var(--pri);color:#fff;border:2px solid var(--pri);cursor:pointer;font:inherit;font-weight:800}.cc .btn.alt{background:transparent;color:var(--pri)}
@media(prefers-reduced-motion:reduce){.cc .evc,.cc details.acc>summary::after{transition:none}}
.sheet{max-width:820px;margin:0 auto 26px;padding:22px 26px;border:1px solid var(--line);border-radius:14px;background:var(--card)}.sheet h2{margin:0 0 4px;font-size:1.5rem}.sheet h3{margin:14px 0 4px}.sheet .tag{font-size:.9rem;color:var(--mut)}.sheet table{font-size:.88rem;min-width:0}.sheet li,.sheet td,.sheet p{line-height:1.4}
@media print{@page{size:letter;margin:.5in .5in .5in .9in}header,footer,.crumbs,.noprint,.toc,#skip,.skip,nav[aria-label=Breadcrumb]{display:none!important}body{background:#fff!important;color:#000!important;font-size:10.5pt}.sheet{border:0;border-radius:0;padding:0;margin:0;max-width:none;background:#fff;break-after:page;page-break-after:always}.sheet:last-of-type{break-after:auto;page-break-after:auto}.sheet table{width:100%;font-size:9pt}.sheet th,.sheet td{border:1px solid #444!important;padding:3px 5px!important;color:#000!important;background:#fff!important}.sheet h2{font-size:15pt}.sheet h3{font-size:11pt}.bd{border:1px solid #000;background:#fff!important;color:#000!important}a{color:#000;text-decoration:none}tr,li{break-inside:avoid}}
'''

def _ev(cls,eid,title,sub,blocks):
    return '<section id="%s" class="%s"><div class="evh"><div><h2>%s</h2><p>%s</p></div></div>%s</section>'%(eid,cls,title,sub,''.join(blocks))

BODY='''<div class="wrap hc cc"><h1>Crash course: Circuit Lab, Meteorology, Hovercraft</h1>
<p class="lead">Written from the 2027 Division B rules for the Mira Loma Invitational, Saturday 5 December 2026. The tournament says it follows the 2027 national rules, so confirm anything unusual with your event supervisor.</p>
<div class="actions noprint"><a class="btn" href="/guides/crash-course/binder/">Binder sheets to print</a><a class="btn alt" href="/guides/crash-course/binder.pdf">Download the PDF</a><a class="btn alt" href="/guides/hovercraft/">Hovercraft calculators</a></div>
<div class="ev3"><a class="evc c1" href="#circuit"><b>Circuit Lab</b><span>Written + hands-on. Notes on paper, any size.</span></a><a class="evc c2" href="#met"><b>Meteorology</b><span>Maps and data. One three-ring binder.</span></a><a class="evc c3" href="#hover"><b>Hovercraft</b><span>Impound. 8 minutes, two runs.</span></a></div>
<nav class="toc" aria-label="On this page"><a href="#circuit">Circuit Lab</a><a href="#met">Meteorology</a><a href="#hover">Hovercraft</a><a href="#day">Saturday checklist</a></nav>
<div class="note"><b>How to use it.</b> Read the simplified rules first, then the formula tables, then do the quick check. Badges: <span class="bd on">On the test</span> <span class="bd sn">States/Nationals only</span> <span class="bd no">Not tested</span>. Practise in the <a href="/app/">trainers</a>.</div>
'''+_ev('c1','circuit','Circuit Lab B','Written test (50–75%) and hands-on stations (25–50%)',[D('Simplified rules',CL_RULES),D('What the written test covers',CL_TOPICS),D('Know cold (all on the test)',CL_KNOW),D('Hands-on stations: how to win them',CL_HANDS),D('Traps and a quick check','<h3>Traps</h3>'+CL_TRAPS+'<div class="quick"><h3>Quick check</h3>'+CL_CHECK+'</div>'),'<div class="note warn"><b>Capacitors and coils.</b> The 2027 rules leave out capacitance and inductance for Circuit Lab, so skip them for that event. They matter only inside your hovercraft (relay timing).</div>'])+_ev('c2','met','Meteorology B: severe weather and storms','Maps, data and images. Binder only.',[D('Simplified rules',MET_RULES),D('What is covered',MET_TOPICS),D('Know cold',MET_KNOW),D('Binder tabs to make',MET_BINDER,False),D('Traps and a quick check','<h3>Traps</h3>'+MET_TRAPS+'<div class="quick"><h3>Quick check</h3>'+MET_CHECK+'</div>')])+_ev('c3','hover','Hovercraft B','Built before the day. Impound required.',[D('Simplified rules',HV_RULES),D('The run: step by step',HV_RUN),D('Score and numbers',HV_KNOW),D('Run plan and a quick check','<h3>Run plan</h3>'+HV_PLAN+'<div class="quick"><h3>Quick check</h3>'+HV_CHECK+'</div>')])+'''<section id="day"><div class="evh"><div><h2>Saturday checklist</h2></div></div>'''+DAY+'''<p>This is a study aid, not an official rules document. Rules questions go to the event supervisor or the tournament director.</p></section></div>'''

def _sheet(title,tag,parts):return '<article class="sheet"><h2>%s</h2><p class="tag">%s</p>%s</article>'%(title,tag,''.join(parts))
BINDER='''<div class="wrap hc cc"><h1 class="noprint">Binder sheets</h1>
<div class="actions noprint"><button class="btn" id="pr" type="button">Print these sheets</button><a class="btn alt" href="/guides/crash-course/binder.pdf">Download as PDF</a><a class="btn alt" href="/guides/crash-course/">Back to the crash course</a></div>
<p class="noprint">Nine pages, one topic per page, with extra room on the left edge for a three-hole punch. Print on letter paper. Meteorology needs a three-ring binder with everything on the rings. Circuit Lab notes can be loose pages. Hovercraft notes must be impounded with the vehicle.</p>
'''+_sheet('Circuit Lab B: rules in brief','2027 Division B. Team of 2, about 50 minutes. Calculator: Class III.',[CL_RULES,'<h3>Written test topics</h3>',CL_TOPICS])\
+_sheet('Circuit Lab B: formulas','Everything here is on the test (Kirchhoff is States/Nationals).',[CL_KNOW])\
+_sheet('Circuit Lab B: hands-on stations','Likely tasks and how to do them.',[CL_HANDS,'<h3>Traps</h3>',CL_TRAPS])\
+_sheet('Meteorology B: rules in brief','2027 Severe Weather & Storms. One three-ring binder. Class II calculators.',[MET_RULES,'<h3>Binder tabs</h3>',MET_BINDER])\
+_sheet('Meteorology B: topics covered','At least half the questions use maps, graphs, images or tables.',[MET_TOPICS])\
+_sheet('Meteorology B: know cold (1 of 2)','Ingredients, satellite, radar, scales, hurricanes.',[T(MET_ROWS[:8])])\
+_sheet('Meteorology B: know cold (2 of 2)','Storms, precipitation, winter, maps, safety.',[T(MET_ROWS[8:]),'<h3>Traps</h3>',MET_TRAPS])\
+_sheet('Hovercraft B: rules in brief','2027 Division B. Team of 2, about 10 minutes, impound required.',[HV_RULES])\
+_sheet('Hovercraft B: the run and the score','Eight minutes, two runs, no practice.',[HV_RUN,HV_KNOW,'<h3>Run plan</h3>',HV_PLAN])\
+'</div>'
JS='''document.addEventListener('DOMContentLoaded',function(){var b=document.getElementById('pr');if(b)b.addEventListener('click',function(){window.print()})});'''
