# -*- coding: utf-8 -*-
"""Extra detailed Circuit Lab pages for the binder: worked examples with numbers computed here."""
import sys
sys.path.insert(0,'src')
from crash import T,_sheet
H2=('Item','Detail')
def g(x,n=3):
    s=('%.'+str(n)+'g')%x
    return s
def fig(svg,cap):return '<figure class="fig">%s<figcaption>%s</figcaption></figure>'%(svg,cap)
def wk(t,*lines,ans=''):return '<div class="wk"><h4>%s</h4>%s%s</div>'%(t,''.join('<p>%s</p>'%l for l in lines),('<p class="ans">%s</p>'%ans if ans else ''))
def call(t,b,warn=False):return '<div class="call%s"><b>%s</b> %s</div>'%(' warn' if warn else '',t,b)
def sheet(title,tag,*parts):return '<article class="sheet"><h2>%s</h2><p class="tag">%s</p>%s</article>'%(title,tag,''.join(parts))
def tb(head,rows,cls=''):
    return '<div class="tbl"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'%(cls,''.join('<th>%s</th>'%h for h in head),''.join('<tr>%s</tr>'%''.join('<td>%s</td>'%c for c in r) for r in rows))

COL={'black':'#111','brown':'#7a4a21','red':'#c0392b','orange':'#e67e22','yellow':'#f1c40f','green':'#27ae60','blue':'#2e6fd0','violet':'#8e44ad','grey':'#7f8c8d','white':'#fff','gold':'#c9a227','silver':'#b8bec6'}
def resistor(bands,w=360):
    x0=84;out=['<svg viewBox="0 0 %d 64" width="%d" role="img" aria-label="Resistor with bands %s" xmlns="http://www.w3.org/2000/svg">'%(w,w,', '.join(bands))]
    out.append('<line x1="0" y1="32" x2="%d" y2="32" stroke="#566174" stroke-width="3"/>'%w)
    out.append('<rect x="56" y="10" width="%d" height="44" rx="14" fill="#e9d9b8" stroke="#8b7a55" stroke-width="1.5"/>'%(w-112))
    n=len(bands);span=w-112-56
    for i,b in enumerate(bands):
        x=56+28+i*(span/(max(n-1,1)))*0.9
        out.append('<rect x="%.1f" y="10" width="10" height="44" fill="%s" stroke="#444" stroke-width=".6"/>'%(x,COL[b]))
    out.append('</svg>');return ''.join(out)

def breadboard():
    s=['<svg viewBox="0 0 420 190" width="560" role="img" aria-label="Breadboard: power rails along the top and bottom, five-hole strips in the middle" xmlns="http://www.w3.org/2000/svg">']
    s.append('<rect x="2" y="2" width="416" height="186" rx="8" fill="#f3f5f4" stroke="#8a93a3"/>')
    for r,(y,c,l) in enumerate([(14,'#c0392b','+'),(28,'#2e6fd0','−'),(150,'#c0392b','+'),(164,'#2e6fd0','−')]):
        s.append('<line x1="20" y1="%d" x2="400" y2="%d" stroke="%s" stroke-width="2"/>'%(y,y,c))
        s.append('<text x="8" y="%d" font-size="10" font-family="sans-serif" fill="%s">%s</text>'%(y+4,c,l))
        for i in range(25):s.append('<circle cx="%d" cy="%d" r="2" fill="#566174"/>'%(24+i*15,y))
    for col in range(14):
        x=40+col*24
        s.append('<line x1="%d" y1="52" x2="%d" y2="88" stroke="#9aa3b1" stroke-width="10" stroke-linecap="round" opacity=".35"/>'%(x,x))
        s.append('<line x1="%d" y1="102" x2="%d" y2="138" stroke="#9aa3b1" stroke-width="10" stroke-linecap="round" opacity=".35"/>'%(x,x))
        for k in range(5):
            s.append('<circle cx="%d" cy="%d" r="2" fill="#18202b"/>'%(x,54+k*8));s.append('<circle cx="%d" cy="%d" r="2" fill="#18202b"/>'%(x,104+k*8))
    s.append('<text x="210" y="97" font-size="9" text-anchor="middle" font-family="sans-serif" fill="#566174">centre gap (chip straddles here)</text>')
    s.append('<text x="40" y="45" font-size="9" font-family="sans-serif" fill="#18202b">a–e strips: 5 holes joined</text>')
    s.append('</svg>');return ''.join(s)

def divider_svg():
    return ('<svg viewBox="0 0 300 130" width="300" role="img" aria-label="Voltage divider: Vin through R1 then R2 to ground, Vout between them" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="12" fill="#18202b">'
     '<g stroke="#18202b" stroke-width="2" fill="none"><path d="M30 20 H120 M120 20 l8 -6 l8 12 l8 -12 l8 12 l8 -12 l8 6 H210 V50 M210 50 l-6 6 l12 8 l-12 8 l12 8 l-6 6 V100 H30"/><path d="M210 80 H260"/></g>'
     '<text x="10" y="24">Vin</text><text x="128" y="42">R1</text><text x="222" y="78">R2</text><text x="264" y="84">Vout</text><text x="10" y="116">0 V</text></svg>')

def pages():
    P=[]
    # A units
    PF=[('p','pico','10⁻¹²','1 pF = 0.000 000 000 001 F'),('n','nano','10⁻⁹','47 nF = 4.7×10⁻⁸ F'),('µ','micro','10⁻⁶','220 µF = 2.2×10⁻⁴ F'),('m','milli','10⁻³','25 mA = 0.025 A'),('k','kilo','10³','4.7 kΩ = 4 700 Ω'),('M','mega','10⁶','2.2 MΩ = 2 200 000 Ω'),('G','giga','10⁹','1 GHz = 10⁹ Hz')]
    P.append(sheet('Units, prefixes, significant figures','Do this before every calculation: convert to base units (A, V, Ω, F, H, s). Most lost points are unit slips, not hard physics.',
        tb(['Prefix','Name','Power','Example'],PF,'nofirst'),
        '<h3>Quick conversions</h3>',
        tb(['Quantity','Rule','Example'],[('Current','mA ÷ 1000 = A','350 mA = 0.350 A'),('Resistance','kΩ × 1000 = Ω','2.2 kΩ = 2 200 Ω'),('Capacitance','µF × 10⁻⁶ = F','100 µF = 1.0×10⁻⁴ F'),('Time','ms ÷ 1000 = s; min × 60 = s','12 ms = 0.012 s'),('Energy','kWh × 3.6×10⁶ = J','0.5 kWh = 1.8×10⁶ J'),('Charge','mAh × 3.6 = C','2 000 mAh = 7 200 C')],'nofirst'),
        '<h3>Significant figures</h3>',
        '<ul><li>Non-zero digits always count. Zeros between digits count. Leading zeros do not (0.0042 has two).</li><li>Multiply or divide: keep as many figures as the least precise number. Add or subtract: keep the fewest decimal places.</li><li>Do not round in the middle of a calculation. Round once, at the end, and state the unit.</li><li>Scientific notation shows the precision: 4.70×10³ Ω has three figures, 4.7×10³ has two.</li><li>Calculator: use the EXP or EE key. 4.7 EE 3 means 4.7×10³.</li></ul>'))
    # B colour code
    dig=[('0','black'),('1','brown'),('2','red'),('3','orange'),('4','yellow'),('5','green'),('6','blue'),('7','violet'),('8','grey'),('9','white')]
    P.append(sheet('Resistor colour code','Four bands: digit, digit, multiplier, tolerance. Five bands: digit, digit, digit, multiplier, tolerance. Read from the end with the band nearest the edge.',
        tb(['Colour','Digit','Multiplier','Tolerance'],[(c.title(),d,'×10<sup>%s</sup>'%d,{'brown':'±1%','red':'±2%','green':'±0.5%','blue':'±0.25%','violet':'±0.1%','grey':'±0.05%'}.get(c,'')) for d,c in dig]+[('Gold','','×0.1','±5%'),('Silver','','×0.01','±10%')],'nofirst'),
        '<div class="figrow">'+fig(resistor(['brown','black','red','gold'],240),'Brown, black, red, gold = 10 × 10² = 1.0 kΩ, ±5% (950–1 050 Ω).')+fig(resistor(['yellow','violet','orange','gold'],240),'Yellow, violet, orange, gold = 47 × 10³ = 47 kΩ, ±5%.')+fig(resistor(['red','red','black','brown','brown'],240),'Five bands: 220 × 10¹ = 2.2 kΩ, ±1%.')+'</div>',
        call('Memory line.','Black Brown Red Orange Yellow Green Blue Violet Grey White = 0 to 9. A resistor measured out of circuit with a meter beats the colours: use the colours to check.')))
    # C worked series/parallel
    R=[220,330,470];Rs=sum(R);I=9/Rs
    p3=1/(1/100+1/150+1/300)
    pr=120*60/(120+60);Rt=60+pr;It=20/Rt;Vp=It*pr
    P.append(sheet('Worked examples 1: series and parallel','Each example: write the formula, substitute with units, then box the answer.',
        wk('A. Series string','220 Ω + 330 Ω + 470 Ω in series across 9 V. Find I and the voltage across the 330 Ω.','R = 220 + 330 + 470 = %d Ω. I = V/R = 9 / %d = %s A = %s mA. V₃₃₀ = I·R = %s × 330 = %s V.'%(Rs,Rs,g(I),g(I*1000),g(I),g(I*330)),ans='Answer: %s mA, %s V.'%(g(I*1000),g(I*330))),
        wk('B. Three in parallel','100 Ω, 150 Ω and 300 Ω in parallel.','1/R = 1/100 + 1/150 + 1/300 = 0.0100 + 0.00667 + 0.00333 = 0.0200 S, so R = 1 / 0.0200.',ans='Answer: %g Ω (always less than the smallest, 100 Ω).'%p3),
        wk('C. Series plus parallel','60 Ω in series with a 120 Ω ‖ 60 Ω pair, 20 V supply. Find total current, the pair voltage and the current in each parallel branch.','Pair = 120·60 / 180 = %g Ω. Total = 60 + %g = %g Ω. I = 20 / %g = %s A. Pair voltage = %s × %g = %s V.'%(pr,pr,Rt,Rt,g(It),g(It),pr,g(Vp)),'I₁₂₀ = %s / 120 = %s mA. I₆₀ = %s / 60 = %s mA. Check: %s + %s = %s mA.'%(g(Vp),g(Vp/120*1000),g(Vp),g(Vp/60*1000),g(Vp/120*1000),g(Vp/60*1000),g(It*1000)),ans='Answer: 0.200 A; 8.00 V; 66.7 mA and 133 mA.'),
        wk('D. Power in a resistor','Series 60 Ω in example C.','P = I²R = 0.200² × 60 = 2.4 W. A ¼ W resistor would burn out: check power ratings in the hands-on tasks.',ans='Answer: 2.4 W.')))
    # D divider, internal resistance, wheatstone, LED
    vo=12*3.3/8;Rl=5000;vl=10*Rl/(10000+Rl);
    I1=9/(1.5+4.5);Vt=9-I1*1.5;
    r=(6.0-5.5)/(5.5/10)
    Rx=1500*2000/1000
    Iled=(5-2)/220
    P.append(sheet('Worked examples 2: voltage dividers','The divider is the most common circuit on the test. Learn it and the loaded version.',
        fig(divider_svg(),'V<sub>out</sub> = V<sub>in</sub> × R₂ / (R₁ + R₂). R₂ is the resistor you measure across.'),
        wk('A. Divider','12 V, R₁ = 4.7 kΩ, R₂ = 3.3 kΩ.','Vout = 12 × 3 300 / (4 700 + 3 300) = 12 × 3 300 / 8 000.',ans='Answer: %.2f V.'%vo),
        wk('B. Loaded divider','10 V across 10 kΩ and 10 kΩ. A 10 kΩ load is added across the lower resistor.','Lower pair = 10k ‖ 10k = 5 kΩ. Vout = 10 × 5 / (10 + 5). Unloaded it was 5.00 V: loading pulls it down, and a meter with low resistance does the same.',ans='Answer: %.2f V.'%vl),
        ))
    P.append(sheet('Worked examples 3: internal resistance, bridges, LEDs','Three more patterns that appear on every invitational.',
        wk('C. Internal resistance','9.0 V battery, r = 1.5 Ω, load 4.5 Ω.','I = EMF/(r + R) = 9 / 6.0 = %.2f A. Terminal voltage = 9 − 1.5 × 1.5 = %.2f V. Load power = I²R = %.2f W. Lost inside = I²r = %.2f W.'%(I1,Vt,I1**2*4.5,I1**2*1.5),ans='Answer: 1.50 A; 6.75 V; 10.1 W; 3.38 W.'),
        wk('D. Measuring r','Open-circuit reading 6.00 V. With a 10.0 Ω load the terminal reads 5.50 V.','I = 5.50 / 10.0 = 0.550 A. r = (6.00 − 5.50) / 0.550.',ans='Answer: %.2f Ω.'%r),
        wk('E. Balanced Wheatstone bridge','R₁ = 1.0 kΩ, R₂ = 2.0 kΩ, R₃ = 1.5 kΩ, meter reads 0 V.','R₁/R₂ = R₃/Rx, so Rx = R₃·R₂/R₁ = 1 500 × 2 000 / 1 000.',ans='Answer: %d Ω = 3.0 kΩ.'%Rx),
        wk('F. LED resistor','5 V supply, red LED drops 2.0 V, wanted 15 mA.','R = (5 − 2.0) / 0.015 = 200 Ω. Nearest standard value 220 Ω gives I = 3.0 / 220 = %.1f mA.'%(Iled*1000),ans='Answer: 200 Ω; use 220 Ω (%.1f mA).'%(Iled*1000))))
    # E Kirchhoff
    V=(12/2+6/1)/(1/2+1/1+1/3);I1k=(12-V)/2;I3=(6-V)/1;I2=V/3
    P.append(sheet('Worked example 4: Kirchhoff, two loops (States/Nationals)','Use node voltage: fewer unknowns than loop currents. Write each branch current as (V_source − V_node)/R.',
        wk('Circuit','Left branch: 12 V source with 2 Ω. Right branch: 6 V source with 1 Ω. Middle branch: 3 Ω to ground. Find the middle node voltage V.','Current law at the node: (12 − V)/2 + (6 − V)/1 = V/3.','Multiply by 6: 3(12 − V) + 6(6 − V) = 2V → 72 = 11V → V = %.3f V.'%V,ans='V = %.3f V'%V),
        wk('Branch currents','','I₁ = (12 − %.3f)/2 = %.3f A. I₃ = (6 − %.3f)/1 = %.3f A (negative: current flows INTO the 6 V source, it is charging). I₂ = %.3f / 3 = %.3f A.'%(V,I1k,V,I3,V,I2),'Check: I₂ + charging current = %.3f + %.3f = %.3f A = I₁.'%(I2,-I3,I2-I3),ans='Answer: %.2f A, %.2f A (into source), %.2f A.'%(I1k,-I3,I2)),
        call('Method.','1) Choose a ground node. 2) Label the other nodes. 3) For each node write current in = current out using (V_a − V_b)/R. 4) Solve. 5) Check by adding currents at one node you did not use.')))
    # F meters
    P.append(sheet('Meters and measurement','Hands-on tasks give points for correct technique, not only the final number.',
        T([('Voltage','Meter in PARALLEL across the part. Set the dial to V (DC or AC). Red lead to the higher potential: a negative reading just means the leads are swapped.'),
           ('Current','Meter in SERIES: break the circuit and put the meter in the gap. Move the red lead to the A or mA jack first. Never put an ammeter across a source: it is a short circuit.'),
           ('Resistance','Power OFF. Take the resistor out of circuit, or at least one end. Touching the leads with your fingers adds your own resistance in parallel.'),
           ('Continuity','Beeper mode. Tests wires, fuses and switches. Always with the power off.'),
           ('Diode test','Meter shows the forward drop, about 0.5–0.7 V for silicon and 1.8–3.3 V for an LED. Reverse shows OL (open).'),
           ('Ranges','Start high and step down. Reading “OL” or “1.” means over range: pick a bigger range. More digits are more precise, not more accurate.'),
           ('Reading analog','Look straight on, avoid parallax. Estimate one digit between the smallest marks. Record the unit and the range.'),
           ('Loading','A voltmeter has big resistance (about 10 MΩ). Across a 1 MΩ divider it still shifts the reading by about 9%. An ammeter adds a small series resistance.'),
           ('Uncertainty','Report ± half the smallest division, or the stated tolerance. Resistor ±5% means a 1 kΩ part can read 950–1050 Ω and still be fine.')],('Measure','Technique')),
        call('Safety.','Power off before rebuilding. Hot resistors and wires can burn. Never work with mains voltage on this event.',True)))
    # G breadboard
    P.append(sheet('Breadboard and building a circuit','Points are for working circuits built cleanly, so use short wires and keep the colours consistent.',
        fig(breadboard(),'Each column of five holes (a–e and f–j) is joined. The centre gap splits the two halves. Power rails run along the whole length (some boards split them in the middle).'),
        T([('Colours','Red = supply (+). Black or blue = ground (−). Use other colours for signals.'),
           ('Build order','1) Place parts. 2) Add ground wires. 3) Add signal wires. 4) Last of all connect the power. Reverse to take it apart.'),
           ('Series LED','Power rail + → resistor (row A) → LED long leg (the anode, +) in the same row → LED short leg (cathode, −) → ground rail.'),
           ('Divider','Two resistors in the same column strip: top one to +, bottom to ground. Measure Vout from the shared strip to ground.'),
           ('Chips','Straddle the centre gap. Notch marks pin 1 (top left). Power pin and ground pin first, inputs second.'),
           ('Check list','No loose ends. No part leg touching another. No wire crossing a hot part. Tug each wire lightly before power.')],('Topic','How')),
        call('Troubleshoot in this order.','Power → ground → part orientation → a gap on a strip → bad part. Change one thing at a time.')))
    # H logic
    P.append(sheet('Digital logic: gates, truth tables, NAND builds','Written topic viii. Combinational logic only. Know the symbols and the tables.',
        tb(['A','B','AND','OR','NAND','NOR','XOR'],[(a,b,a&b,a|b,1-(a&b),1-(a|b),a^b) for a in (0,1) for b in (0,1)],'num'),
        T([('NOT','Output is the opposite: 0 → 1, 1 → 0.'),
           ('De Morgan','NOT(A AND B) = (NOT A) OR (NOT B). NOT(A OR B) = (NOT A) AND (NOT B).'),
           ('NAND is universal','NOT A = NAND(A, A). AND = NOT(NAND(A,B)): 2 gates. OR = NAND(NOT A, NOT B): 3 gates.'),
           ('7400 chip','Quad NAND. Pin 14 = +5 V, pin 7 = ground. Gate pairs: (1,2→3), (4,5→6), (9,10→8), (12,13→11).'),
           ('Reading expressions','Evaluate inner brackets first. Write a full truth table when stuck: 2ⁿ rows.'),
           ('Binary','Place values 1, 2, 4, 8, 16, 32. 45 = 32+8+4+1 = 101101. 1011₂ = 11. Hex: A = 10 … F = 15; B6₁₆ = 182.'),
           ('Logic levels','TTL: low ≤ 0.8 V, high ≥ 2.0 V. An unconnected input “floats”; tie it high or low.')],('Topic','Rule'))))
    # I AC/DC
    P.append(sheet('AC, DC and the meter on the outlet','AC theory beyond the basics is not tested. These are the numbers the test uses.',
        T([('DC','Steady voltage in one direction: batteries, USB. Polarity matters.'),
           ('AC','Voltage alternates. US mains: 60 Hz, so period T = 1/f = 16.7 ms.'),
           ('RMS and peak','V<sub>rms</sub> = V<sub>peak</sub>/√2 = 0.707 V<sub>peak</sub>. Mains 120 V<sub>rms</sub> peaks at %.0f V; peak-to-peak %.0f V.'%(120*2**.5,240*2**.5)),
           ('Power','Use RMS in P = V²/R. A 60 W lamp at 120 V draws 0.50 A and has R = 240 Ω hot.'),
           ('Rectifier','A diode passes one half of the wave. Half-wave peak output = V<sub>peak</sub> − 0.7 V. Full wave uses four diodes (bridge): two diode drops, 1.4 V.'),
           ('Grid loss','P<sub>loss</sub> = I²R of the line. Raising voltage lowers current for the same power, which is why long lines run at high voltage.')],('Topic','Number'))))
    # J practice
    P.append(sheet('Practice problems (answers on the next line)','Cover the answers, work each one with units, then check.',
        '<div class="two"><div>'+''.join('<div class="wk"><h4>%d</h4><p>%s</p><p class="ans">%s</p></div>'%(i+1,q,a) for i,(q,a) in enumerate([
        ('A 12 V battery drives 40 mA. What is the power?','0.48 W'),
        ('Two 100 Ω resistors in parallel, 5 V. Total current?','R = 50 Ω, I = 0.10 A'),
        ('Find R: 3.0 V across it, 15 mA through it.','200 Ω'),
        ('A 2 000 mAh battery powers a 250 mA load. Run time?','8.0 h'),
        ('What does a 1.5 kΩ resistor with a 6 V drop dissipate?','24 mW'),
        ('1.0 kW heater runs 3 h at 15 cents/kWh. Cost?','45 cents'),
        ('Charge moved by 2.0 A in 30 s?','60 C')]))+'</div><div>'+''.join('<div class="wk"><h4>%d</h4><p>%s</p><p class="ans">%s</p></div>'%(i+8,q,a) for i,(q,a) in enumerate([
        ('Electrons in 1.0 C? (e = 1.6×10⁻¹⁹ C)','6.3×10¹⁸'),
        ('Force between 2.0 µC and 3.0 µC at 0.30 m?','0.60 N (k·q₁q₂/r² = 9×10⁹×6×10⁻¹²/0.09)'),
        ('A 220 Ω and 330 Ω in series across 5.5 V. V across the 330?','3.3 V'),
        ('NAND of 1 and 1?','0'),
        ('Convert 10110 (binary) to decimal.','22'),
        ('Mains 120 V rms: peak voltage?','170 V'),
        ('LED 1.8 V, 5 V supply, 10 mA: resistor?','320 Ω (use 330 Ω)')]))+'</div></div>'))
    return P
if __name__=='__main__':print(len(pages()))
