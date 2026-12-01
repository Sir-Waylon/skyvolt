# -*- coding: utf-8 -*-
"""Mira Loma Invitational crash course (Skyvolt): Circuit Lab B, Meteorology B, Hovercraft B. Static page, reuses hovercraft.py CSS (.hc)."""
BODY='''<div class="wrap hc"><h1>Crash course: Circuit Lab, Meteorology, Hovercraft</h1>
<p class="lead">Mira Loma Invitational, Saturday 5 December 2026. Impound opens 7:30 am, events start 8:10 am, awards about 5:00 pm. The tournament says it follows the 2027 national rules, so check the rules sheet and your supervisors’ instructions on the day.</p>
<nav class="toc" aria-label="On this page"><a href="#plan">Two-day plan</a><a href="#circuit">Circuit Lab</a><a href="#met">Meteorology</a><a href="#hover">Hovercraft</a><a href="#day">Saturday checklist</a></nav>
<div class="note"><b>How to use it.</b> Read one section a night, do the quick check at the end of each, then spend the rest of your time in the trainers. Do not try to learn new topics on Friday night.</div>

<h2 id="plan">Two-day plan (about 30 minutes a day)</h2>
<div class="tbl"><table><thead><tr><th>When</th><th>Do this</th></tr></thead><tbody>
<tr><td>Tuesday and Wednesday</td><td>Read Circuit Lab and Meteorology below. Then 15 minutes of mixed practice in <a href="/app/">Voltaic and Stratus</a> on the topics you miss most.</td></tr>
<tr><td>Thursday</td><td>Read the Hovercraft section and use the <a href="/guides/hovercraft/">score and relay calculators</a> with your team’s numbers. Run your craft and write down every time.</td></tr>
<tr><td>Friday</td><td>Light review only: the formula boxes and the “traps” lists. Pack the bag. Sleep.</td></tr></tbody></table></div>

<h2 id="circuit">Circuit Lab B</h2>
<h3>Know cold</h3>
<div class="tbl"><table><thead><tr><th>Topic</th><th>Rule</th></tr></thead><tbody>
<tr><td>Ohm and power</td><td>V = IR. P = VI = I²R = V²/R. Energy E = P·t.</td></tr>
<tr><td>Series, parallel</td><td>Resistors: series add; parallel 1/R = 1/R₁ + 1/R₂ (two resistors: R₁R₂/(R₁+R₂)). Capacitors are the opposite: parallel add, series use the reciprocal rule.</td></tr>
<tr><td>Dividers</td><td>V_out = V·R₂/(R₁+R₂). A load across R₂ lowers it, because R₂ ‖ load is smaller.</td></tr>
<tr><td>Kirchhoff</td><td>Current in = current out at a node. Voltages around a loop add to zero.</td></tr>
<tr><td>Real battery</td><td>V_terminal = EMF − I·r. Maximum power to a load when R_load = r; the efficiency is then only 50%.</td></tr>
<tr><td>Capacitors</td><td>Q = CV. Energy ½CV². τ = RC. Charging v = Vs(1 − e^(−t/τ)). Discharging v = V₀e^(−t/τ). About 63% after 1τ, 99% after 5τ. Time between two voltages: t = RC·ln(V₀/V₁).</td></tr>
<tr><td>Inductors</td><td>τ = L/R. V = L·dI/dt. Energy ½LI². A flyback diode goes across the coil, reverse-biased in normal operation.</td></tr>
<tr><td>Diodes, LEDs</td><td>Resistor for an LED: R = (Vs − Vf)/I. A diode conducts one way only.</td></tr>
<tr><td>AC</td><td>V_rms = V_peak/√2. f = 1/T.</td></tr>
<tr><td>Meters</td><td>Ammeter in series (tiny resistance). Voltmeter in parallel (huge resistance, but it still loads small-value circuits).</td></tr>
<tr><td>Bridge</td><td>Balanced when R₁/R₂ = R₃/R₄. The meter then reads zero.</td></tr>
<tr><td>Logic</td><td>NAND = NOT(AND): output 0 only when all inputs are 1. NOR = NOT(OR): output 1 only when all inputs are 0. XOR: 1 when the inputs differ.</td></tr></tbody></table></div>
<h3>Traps that cost points</h3>
<ul><li>Prefix slips: µ = 10⁻⁶, m = 10⁻³, k = 10³. Convert before you multiply.</li>
<li>Stopping early: power when energy is asked, current when voltage is asked.</li>
<li>Using the resistor rules for capacitors.</li>
<li>Forgetting that a load, a meter or a wire resistance changes the circuit you analysed.</li>
<li>A balanced bridge does not mean all four resistors are equal.</li></ul>
<h3>Quick check (answers below)</h3>
<ol><li>A 100 µF capacitor charges through 10 kΩ. What is τ?</li><li>12 V across two equal resistors in series. Voltage across one?</li><li>A 9 V supply, a 2 V LED, 20 mA. Resistor?</li><li>Peak of a sine is 10 V. RMS?</li></ol>
<p><b>Answers:</b> 1) 1 s. 2) 6 V. 3) 350 Ω. 4) about 7.07 V.</p>

<h2 id="met">Meteorology B (severe storms)</h2>
<h3>Know cold</h3>
<div class="tbl"><table><thead><tr><th>Topic</th><th>Rule</th></tr></thead><tbody>
<tr><td>Ingredients</td><td>Moisture, instability, lift, wind shear. Supercells also need strong, veering shear.</td></tr>
<tr><td>Stability</td><td>Dry parcels cool 9.8 °C per km. Saturated parcels cool less (about 6 °C per km). If the environment cools faster than the parcel would, the air is unstable. Negative lifted index = unstable.</td></tr>
<tr><td>CAPE and CIN</td><td>CAPE is the energy available to rise. CIN is the cap that stops it. Maximum updraft ≈ √(2·CAPE). High CAPE with a strong cap can give no storms.</td></tr>
<tr><td>Cloud base</td><td>About 125 m per °C of the temperature minus dew point spread. Relative humidity ≈ 100 − 5(T − Td) for small spreads.</td></tr>
<tr><td>Lightning</td><td>Flash to bang: 3 seconds per km (5 seconds per mile). Lightning has several return strokes, which is why it flickers.</td></tr>
<tr><td>Radar</td><td>Range = c·t/2. Reflectivity (dBZ): every +10 dBZ is 10× the returned power. Velocity: inbound next to outbound = rotation. Vrot = (V_out − V_in)/2. Hook echo and a rotating wall cloud point to a supercell.</td></tr>
<tr><td>Severe criteria</td><td>Hail 1 inch or larger, winds 58 mph or more, or a tornado.</td></tr>
<tr><td>EF scale (mph)</td><td>EF0 65–85, EF1 86–110, EF2 111–135, EF3 136–165, EF4 166–200, EF5 over 200.</td></tr>
<tr><td>Hurricanes</td><td>Saffir-Simpson: Cat 1 74–95, 2 96–110, 3 111–129, 4 130–156, 5 157+. Strongest winds in the right-front quadrant. Shear and cold or dry air weaken them.</td></tr>
<tr><td>Warnings</td><td>Watch = conditions are favourable. Warning = it is happening or imminent. Flood depth: 6 inches can knock you down, 12 inches can float a car.</td></tr>
<tr><td>Winter</td><td>Freezing rain: warm layer aloft and a shallow sub-freezing layer at the ground. Sleet: a deep cold layer refreezes the drops. Lake-effect snow needs about 13 °C or more between the lake and the 850 mb air. Blizzard: 35 mph wind, visibility under ¼ mile, 3 hours.</td></tr>
<tr><td>Wind and heat</td><td>Straight-line wind damage lies in one direction (downburst, derecho); tornado damage converges. Heat waves sit under upper ridges: sinking air warms and the sky stays clear.</td></tr>
<tr><td>Reading maps</td><td>METAR 27015G25KT = wind from 270° (west) at 15 kt, gusting 25 kt. Station-model barbs: full 10 kt, half 5 kt, flag 50 kt. Veering = clockwise turning with height. Wind direction is where it comes FROM.</td></tr></tbody></table></div>
<h3>Traps that cost points</h3>
<ul><li>Mixing watch and warning; mixing veering and backing; reading wind direction as where it goes.</li><li>Forgetting the factor of 2 in radar range.</li><li>Saying “more CAPE means storms”. You need lift and a way past the cap.</li><li>Calling any ice sleet. Check which layer is below freezing.</li></ul>
<h3>Quick check (answers below)</h3>
<ol><li>Surface 30 °C, dew point 18 °C. Cloud base?</li><li>An echo returns after 2 ms. Range?</li><li>140 mph tornado. EF rating?</li><li>Thunder 15 s after the flash. Distance?</li></ol>
<p><b>Answers:</b> 1) about 1500 m. 2) 300 km. 3) EF3. 4) 5 km.</p>

<h2 id="hover">Hovercraft B</h2>
<p>The full rules summary and calculators are in the <a href="/guides/hovercraft/">Hovercraft B guide</a>. Here is what to rehearse.</p>
<div class="tbl"><table><thead><tr><th>Topic</th><th>Rule</th></tr></thead><tbody>
<tr><td>Score</td><td>Run Score = Distance (40) + Time (40) + Mass (20). Time Score = 40(1 − |t − TT|/TT). Hitting the Target Time is worth the most. Being 10% off costs 4 points.</td></tr>
<tr><td>Ramp</td><td>Using the optional ramp halves the Distance Score and makes the Mass Score zero. Only take it if your craft cannot clear the track without it.</td></tr>
<tr><td>Penalties</td><td>Construction ×0.8, competition ×0.9, missed impound ×0.7. Arrive at impound on time.</td></tr>
<tr><td>Electrical</td><td>Batteries: store-bought, label voltage at most 12.0 V between any two points, no lithium or lead. No integrated circuits. Fans need shields and every motor needs a manual switch.</td></tr>
<tr><td>Competition</td><td>8 minutes, two runs, no practice runs. You choose the nickel load for each run, so decide before you step up.</td></tr>
<tr><td>Relay timing</td><td>Hold time t = R_coil · C · ln(V_pull/V_drop). With 385 Ω, 187 µF, 7.67 V and 2.451 V this is about 82 ms. A bigger capacitor makes the hold longer.</td></tr></tbody></table></div>
<h3>Run plan</h3>
<ul><li>Run 1: a safe, repeatable load and settings. Write down the time versus the Target Time.</li><li>Run 2: change ONE thing based on run 1 (load or delay), never two.</li><li>If run 1 was short of time, add delay or mass; if long, reduce it.</li><li>Keep the craft level and the skirt clean; a cracked or wrinkled skirt can change the run more than you expect, so check it before each run.</li></ul>

<h2 id="day">Saturday checklist</h2>
<ul><li>Pack: the hovercraft with spare skirt and tape, spare batteries within the voltage limit, tools, spare wire and fuses or switches, calculator, pencils, water and snacks.</li>
<li>Be at impound by 7:30 am. Check the schedule for your event times and rooms the moment you arrive.</li>
<li>In every test: units first, prefix conversions second, then a sanity check (is the answer the right size?).</li>
<li>If an item is stuck, mark it, move on and come back. Never leave a blank when a good guess is possible.</li>
<li>Keep your cool: one bad event does not decide the day.</li></ul>
<p>Questions about rules or timing go to the event supervisors or the tournament director. This page is a study aid, not an official rules document.</p></div>'''
