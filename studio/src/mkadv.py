# -*- coding: utf-8 -*-
# 35.0: ADVANCED tier. Circuit Lab at near-Division-C level (invitational reality) and Meteorology data-interpretation calculations.
# Every numeric answer is computed here. Free-text units hold the bare number in that unit (free:true); SI units take the prefix in u.
import json,sys,math
sys.path.insert(0,'src')
from mkvm import NUM,MCQ,fmt
V=[];M=[];C='Circuits';Me='Meteorology'
e0=8.854e-12;k=8.99e9
PF={'µC':1e-6,'nC':1e-9,'µV':1e-6,'µJ':1e-6,'ms':1e-3,'mA':1e-3}
def n(t,sub,tier,q,v,u,h1,h2,sol,trap,fp,tol=0.02):
    v=v*PF.get(u,1)
    V.append(NUM(C,t,sub,tier,q,v,u,h1,h2,sol,trap,fp,tol))
def c(t,sub,tier,q,o,h1,h2,sol,trap,fp):V.append(MCQ(C,t,sub,tier,q,o,h1,h2,sol,trap,fp))
def mn(t,sub,tier,q,v,u,h1,h2,sol,trap,fp,tol=0.03):
    x=NUM(Me,t,sub,tier,q,v,'',h1,h2,sol,trap,fp,tol);x['num']['free']=True;x['num']['show']=fmt(v)+(' '+u if u else '');M.append(x)
def mc(t,sub,tier,q,o,h1,h2,sol,trap,fp):M.append(MCQ(Me,t,sub,tier,q,o,h1,h2,sol,trap,fp))
# ===== CIRCUIT: capacitors =====
for i,(C1,C2,Vs) in enumerate([(2,3,10),(4,6,12),(1,5,6),(3,6,9)]):
    Ce=C1*C2/(C1+C2);Q=Ce*Vs;V1=Q/C1
    n('cap','Capacitance',13,f"Two capacitors, {C1} µF and {C2} µF, are in series with a {Vs} V battery and have fully charged. What is the voltage across the {C1} µF capacitor (V)?",V1,'V','Series capacitors share the same charge.','Find the equivalent capacitance first: C = C1C2/(C1+C2). Then Q = CV, and V1 = Q/C1.',f"Ce = {fmt(Ce)} µF, Q = {fmt(Q)} µC, V1 = Q/C1 = {fmt(V1)} V.",'Splitting the battery voltage equally. The smaller capacitor takes the larger share.',f'v35_cs{i}')
for i,(Q1,C1,C2) in enumerate([(30,2,3),(24,4,2),(60,5,1),(18,3,6)]):
    Vf=Q1/(C1+C2);Qr=Vf*C2
    n('cap','Capacitance',15,f"A {C1} µF capacitor charged to {Q1} µC is connected, plates joined positive to positive, to an uncharged {C2} µF capacitor. What charge ends up on the {C2} µF capacitor (µC)?",Qr,'µC','Total charge is conserved.','They end at the same voltage: V = Qtotal/(C1+C2).',f"V = {Q1}/{C1+C2} = {fmt(Vf)} V, so Q2 = C2·V = {fmt(Qr)} µC.",'Splitting the charge equally.',f'v35_share{i}')
for i,(C0,Vs) in enumerate([(2,12),(5,6),(10,5),(1,20)]):
    E=0.5*C0*1e-6*Vs**2
    n('cap','Capacitance',12,f"A {C0} µF capacitor is charged through a resistor from a {Vs} V battery until it is full. How much energy (in µJ) is dissipated as heat in the resistor?",E*1e6,'µJ','The battery supplies QV in total. The capacitor stores half of that.','The resistor heat equals the energy stored, whatever the resistance.',f"Stored energy ½CV² = {fmt(E*1e6)} µJ. Heat in R = the same, {fmt(E*1e6)} µJ.",'Using the full QV as the heat.',f'v35_heat{i}')
for i,(R,Cc,frac) in enumerate([(10e3,100e-6,0.5),(20e3,50e-6,0.25),(5e3,200e-6,0.1),(47e3,10e-6,0.37)]):
    tau=R*Cc;t=-tau*math.log(frac)
    n('cap','Capacitance',14,f"A {Cc*1e6:g} µF capacitor charged to a voltage discharges through {R/1e3:g} kΩ. How many seconds until its voltage falls to {frac*100:g}% of its starting value?",t,'s','Discharge follows V = V0·e^(−t/RC).','Take the natural log of the fraction.',f"t = −RC·ln({frac}) = {fmt(t)} s.",'Using log base 10, or using 1−frac.',f'v35_dis{i}',tol=0.03)
for i,(kap,mode) in enumerate([(2,'iso'),(3,'iso'),(2,'bat'),(4,'bat')]):
    if mode=='iso':
        c('cap','Capacitance',14,f"A charged capacitor is disconnected from its battery. A dielectric of κ = {kap} is then slid fully between the plates. The electric field between the plates…",[f"is divided by {kap}",f"is multiplied by {kap}","stays the same","drops to zero"],'Isolated means the charge cannot change.','E = σ/(κε₀).',f"Charge stays fixed, so E drops by κ = {kap}.",'Using the battery-connected case.',f'v35_dielI{i}')
    else:
        c('cap','Capacitance',14,f"A capacitor stays connected to its battery while a dielectric of κ = {kap} is slid in. The charge on the plates…",[f"is multiplied by {kap}",f"is divided by {kap}","stays the same","drops to zero"],'The battery holds the voltage fixed.','Q = CV, and C grows by κ.',f"V fixed, C × {kap}, so Q × {kap}.",'Using the isolated case.',f'v35_dielB{i}')
for i,(A,d,Vs) in enumerate([(0.02,1e-3,12),(0.05,2e-3,9),(0.01,0.5e-3,5)]):
    Cc=e0*A/d;Q=Cc*Vs
    n('cap','Capacitance',13,f"A parallel-plate capacitor has plates of area {A*1e4:g} cm² separated by {d*1e3:g} mm of air. It is connected to {Vs} V. How much charge (in nC)? Use ε₀ = 8.85×10⁻¹² F/m.",Q*1e9,'nC','C = ε₀A/d.','Then Q = CV. Convert cm² to m².',f"C = {Cc*1e12:.3g} pF, Q = {Q*1e9:.3g} nC.",'Forgetting cm² → m² (×10⁻⁴).',f'v35_pp{i}')
# steady state with resistor network
for i,(R1,R2,Vs,Cc) in enumerate([(100,200,12,3),(300,600,9,2),(50,150,8,4)]):
    Vc=Vs*R2/(R1+R2);Q=Cc*Vc
    n('cap','Capacitance',12,f"{Vs} V battery, then R1 = {R1} Ω in series with R2 = {R2} Ω. A {Cc} µF capacitor sits across R2. After a long time, what charge (µC) is on it?",Q,'µC','After a long time no current flows through the capacitor, so it is an open circuit.','The voltage across R2 is the divider voltage.',f"V2 = {Vs}×{R2}/{R1+R2} = {fmt(Vc)} V, Q = CV = {fmt(Q)} µC.",'Using the full battery voltage.',f'v35_ss{i}')
# inductors
for i,(L,R) in enumerate([(0.2,40),(0.5,100),(0.05,10)]):
    tau=L/R
    n('mag','Coils & relays',12,f"An inductor of {L} H is in series with a {R} Ω resistor and a battery. What is the time constant L/R (in ms)?",tau*1e3,'ms','τ = L/R.','Multiply by 1000 for ms.',f"τ = {L}/{R} = {tau*1e3:.3g} ms.",'Writing R/L.',f'v35_L{i}')
for i,(L,I) in enumerate([(0.4,3),(2,0.5),(0.1,4)]):
    E=0.5*L*I*I
    n('mag','Coils & relays',11,f"What energy is stored in a {L} H inductor carrying {I} A (J)?",E,'J','Like ½CV², the inductor version has current squared.','U = ½LI².',f"U = ½ × {L} × {I}² = {fmt(E)} J.",'Forgetting to square the current.',f'v35_Ue{i}')
# transformers
for i,(Np,Ns,Vp,Is) in enumerate([(100,400,12,0.5),(500,50,120,2),(200,600,24,0.3)]):
    Vs=Vp*Ns/Np;P=Vs*Is;Ip=P/Vp
    n('mag','Coils & relays',13,f"An ideal transformer has {Np} primary turns and {Ns} secondary turns. The primary is {Vp} V AC. The secondary carries {Is} A. What current (A) does the primary draw?",Ip,'A','Ideal means power in = power out.','Find Vs from the turns ratio, then P = VsIs, then Ip = P/Vp.',f"Vs = {fmt(Vs)} V, P = {fmt(P)} W, Ip = {fmt(Ip)} A.",'Using the same current on both sides.',f'v35_tr{i}')
# magnetism
for i,(q,v,B) in enumerate([(1.6e-19,3e6,0.02),(3.2e-19,2e5,0.5),(1.6e-19,1e7,0.1)]):
    F=q*v*B
    n('mag','Coils & relays',12,f"A charge of {q:.2g} C moves at {v:.2g} m/s perpendicular to a {B} T field. Force (N)?",F,'N','F = qvB sin θ with sin 90° = 1.','Multiply the three numbers.',f"F = {q:.2g}×{v:.2g}×{B} = {F:.3g} N.",'Using the wrong exponent for e.',f'v35_F{i}',tol=0.03)
for i,(v,B) in enumerate([(5,2),(20,0.5),(1e5,0.01)]):
    E=v*B
    n('mag','Coils & relays',14,f"A charge moves straight at {v:g} m/s through perpendicular E and B fields, undeflected. B = {B} T. What is E (N/C)?",E,'N/C','Undeflected means electric and magnetic forces balance.','qE = qvB.',f"E = vB = {E:g} N/C.",'Dividing instead of multiplying.',f'v35_vsel{i}')
for i,(I,B,t,nn) in enumerate([(2e-3,0.5,1e-3,8.5e28),(5e-3,0.2,2e-4,8.5e28)]):
    VH=I*B/(nn*1.6e-19*t)
    n('mag','Coils & relays',16,f"A copper strip is {t*1e3:g} mm thick and carries {I*1e3:g} mA in a {B} T field perpendicular to the strip. With n = 8.5×10²⁸ m⁻³ and e = 1.6×10⁻¹⁹ C, what Hall voltage (in µV)?",VH*1e6,'µV','V_H = IB/(n·e·t).','Convert mm to m and keep the exponents.',f"V_H = {I}×{B}/({nn:.2g}×1.6e-19×{t}) = {VH*1e6:.3g} µV.",'Using the strip width instead of the thickness.',f'v35_hall{i}',tol=0.04)
for i,(q,d,E) in enumerate([(1e-6,0.4,6400),(2e-6,0.1,500),(5e-9,0.2,1e4)]):
    p=q*d;T=p*E
    n('static','Charge & Coulomb',12,f"A dipole of charges ±{q:g} C separated by {d} m sits perpendicular to a {E:g} N/C field. Torque (N·m)?",T,'N·m','Dipole moment p = qd.','τ = pE sin 90°.',f"p = {p:.3g} C·m, τ = {T:.3g} N·m.",'Using p = q/d.',f'v35_tau{i}',tol=0.03)
# spheres connected
for i,(Q1,R1,Q2,R2) in enumerate([(15,2,5,6),(12,3,4,1),(8,4,10,2)]):
    Qt=Q1+Q2;Q2f=Qt*R2/(R1+R2)
    n('static','Charge & Coulomb',14,f"Two metal spheres, radii {R1} cm and {R2} cm, carry {Q1} C and {Q2} C. A wire joins them. What charge ends on the {R2} cm sphere (C)?",Q2f,'C','Joined conductors reach the same potential.','V = kQ/R equal on both, so Q is proportional to R.',f"Qt = {Qt}, Q2 = {Qt}×{R2}/{R1+R2} = {fmt(Q2f)} C.",'Splitting the charge equally.',f'v35_sph{i}')
# Kirchhoff 2-loop
def solve2(a,b_,c_,d,e,f):
    D=a*e-b_*d;return (c_*e-b_*f)/D,(a*f-c_*d)/D
for i,(V1,V2,Ra,Rb,Rc) in enumerate([(12,6,100,200,300),(9,3,50,100,150),(10,5,20,40,60),(24,12,120,60,40)]):
    # left loop: V1 = Ra*I1 + Rb*(I1+I2)  ; right loop: V2 = Rc*I2 + Rb*(I1+I2); I2 is the current in the right battery branch
    I1,I2=solve2(Ra+Rb,Rb,V1,Rb,Rc+Rb,V2);Ib=I1+I2
    n('kirch','Kirchhoff',15,f"Two batteries share a middle resistor. Left branch: {V1} V with {Ra} Ω. Right branch: {V2} V with {Rc} Ω. The shared middle resistor is {Rb} Ω, and both batteries push current down through it. Find the current in the middle resistor (mA).",Ib*1e3,'mA','Write KVL on the left loop and the right loop, with the middle current I1 + I2.',f'Left: {V1} = {Ra}·I1 + {Rb}(I1+I2). Right: {V2} = {Rc}·I2 + {Rb}(I1+I2).',f"I1 = {I1*1e3:.3g} mA, I2 = {I2*1e3:.3g} mA, middle = {Ib*1e3:.3g} mA.",'Giving the middle resistor only one branch current.',f'v35_kvl{i}',tol=0.03)
# diode threshold with variable resistor
for i,(Vs,R1,R2,Vcat,Vf) in enumerate([(12,100,100,6,0.7),(9,200,100,4,0.7),(10,150,150,3.5,0.7)]):
    # divider Va = Vs*Rx/(Rx+R1)? anode node = Vs*Rx/(Rx+R1); need Va>=Vcat+Vf
    need=Vcat+Vf;Rx=need*R1/(Vs-need)
    n('diode','Diodes & LEDs',16,f"A {Vs} V source feeds a divider: R1 = {R1} Ω on top, variable resistor Rx on the bottom. The anode of a silicon diode (drop {Vf} V) connects to the junction. Its cathode sits at a fixed {Vcat} V. What is the smallest Rx (Ω) that lets the diode conduct?",Rx,'Ω','The diode conducts when the anode is Vf above the cathode.',f'Need V_junction = {Vcat}+{Vf}. Divider: V = {Vs}·Rx/(Rx+{R1}).',f"Required V = {need} V, so Rx = need·R1/(Vs−need) = {Rx:.3g} Ω.",'Ignoring the diode’s own 0.7 V.',f'v35_dth{i}',tol=0.03)
# Thevenin
for i,(Vs,R1,R2,RL) in enumerate([(12,100,100,50),(9,60,30,20),(20,200,300,120)]):
    Vth=Vs*R2/(R1+R2);Rth=R1*R2/(R1+R2);IL=Vth/(Rth+RL)
    n('circ','DC circuits',15,f"A {Vs} V source feeds R1 = {R1} Ω in series, then R2 = {R2} Ω to ground. A load of {RL} Ω is connected across R2. Using the Thevenin equivalent seen by the load, what current (mA) flows in the load?",IL*1e3,'mA','Thevenin voltage is the open-circuit divider voltage.','Thevenin resistance is R1 ‖ R2 with the source shorted.',f"Vth = {fmt(Vth)} V, Rth = {fmt(Rth)} Ω, I = Vth/(Rth+RL) = {IL*1e3:.3g} mA.",'Forgetting to short the source for Rth.',f'v35_th{i}')
# power transfer / internal resistance
for i,(E,r,R) in enumerate([(12,2,10),(9,1,8),(6,0.5,5.5)]):
    I=E/(r+R);Vt=E-I*r
    n('virpe','V, I, R, P, E',12,f"A battery has EMF {E} V and internal resistance {r} Ω. It drives a {R} Ω load. What is its terminal voltage (V)?",Vt,'V','Current flows through the internal resistance too.','V_terminal = EMF − I·r.',f"I = {E}/{r+R} = {I:.3g} A, V = {E} − {I:.3g}×{r} = {Vt:.3g} V.",'Saying the terminal voltage equals the EMF.',f'v35_int{i}')
for i,(r,) in enumerate([(2,),(8,),(0.5,)]):
    n('virpe','V, I, R, P, E',13,f"A source with internal resistance {r} Ω supplies a variable load. At what load resistance (Ω) does the load receive maximum power?",r,'Ω','Matched loads.','Maximum power transfer.',"R_load = r.",'Choosing zero or infinity.',f'v35_mpt{i}',tol=0.01)
# ===== METEOROLOGY =====
def es(T):return 6.112*math.exp(17.67*T/(T+243.5))
for i,(T,Td) in enumerate([(30,20),(25,10),(18,12),(35,22),(10,4)]):
    rh=100*es(Td)/es(T)
    mn('obs','Observation tools',14,f"T = {T} °C and dew point = {Td} °C. Using e_s = 6.112·exp(17.67·T/(T+243.5)) hPa, find the relative humidity (%).",rh,'%','RH = e(Td)/e_s(T).','Compute e_s twice: once with Td, once with T.',f"e_s({Td}) = {es(Td):.2f}, e_s({T}) = {es(T):.2f}, RH = {rh:.0f}%.",'Using the ratio of Td to T.',f'v35_rh{i}',tol=0.03)
for i,(e,p) in enumerate([(15,1000),(20,950),(25,1010)]):
    w=622*e/(p-e)
    mn('maps','Maps, station models, METAR',14,f"Vapour pressure is {e} hPa and total pressure is {p} hPa. Mixing ratio w = 622·e/(p − e) in g/kg?",w,'g/kg','Use the formula as given.','Subtract e from p first.',f"w = 622×{e}/({p}−{e}) = {w:.2f} g/kg.",'Dividing by p alone.',f'v35_w{i}')
for i,(T,Td,z) in enumerate([(30,18,1000),(28,16,2500),(25,15,500)]):
    lcl=125*(T-Td)
    Tp=T-9.8*min(z,lcl)/1000-(6*(z-lcl)/1000 if z>lcl else 0)
    mn('upper','Upper air, soundings, CAPE',16,f"A parcel with T = {T} °C and Td = {Td} °C at the ground is lifted to {z} m. Use LCL = 125·(T−Td) m, 9.8 °C/km below the LCL and 6 °C/km above. Temperature at {z} m (°C)?",Tp,'°C','Find the LCL first.','Cool at 9.8 °C/km up to the LCL, then at 6 °C/km.',f"LCL = {lcl:.0f} m. T = {Tp:.1f} °C at {z} m.",'Using one lapse rate all the way.',f'v35_parcel{i}',tol=0.04)
for i,(Tp,Te,h) in enumerate([(2,-1,0),(3,260,0)]):
    pass
for i,(dT,Te,h) in enumerate([(3,260,4000),(2,255,6000),(4,265,3000),(5,270,2000)]):
    cape=9.81*dT/Te*h
    mn('upper','Upper air, soundings, CAPE',17,f"In a single layer {h} m deep, the parcel is {dT} K warmer than the environment, which averages {Te} K. Estimate CAPE ≈ g·(ΔT/Te)·h in J/kg.",cape,'J/kg','Positive buoyancy times depth.','g = 9.81 m/s². Keep Te in kelvin.',f"CAPE ≈ 9.81×{dT}/{Te}×{h} = {cape:.0f} J/kg.",'Using °C for Te.',f'v35_cape{i}',tol=0.04)
for i,(sp1,d1,sp2,d2) in enumerate([(10,180,40,270),(15,160,50,260),(5,120,45,240),(20,200,55,280)]):
    u1=-sp1*math.sin(math.radians(d1));v1=-sp1*math.cos(math.radians(d1));u2=-sp2*math.sin(math.radians(d2));v2=-sp2*math.cos(math.radians(d2))
    sh=math.hypot(u2-u1,v2-v1)
    mn('tstorm','Severe thunderstorms',16,f"Surface wind is {d1:03d}° at {sp1} kt. At 6 km it is {d2:03d}° at {sp2} kt. What is the 0–6 km bulk shear magnitude (kt)? Remember direction is where the wind comes from.",sh,'kt','Break each wind into u and v components.','u = −speed·sin(dir), v = −speed·cos(dir). Subtract, then take the vector length.',f"Shear vector = ({u2-u1:.1f}, {v2-v1:.1f}) so magnitude {sh:.1f} kt.",'Subtracting the speeds only.',f'v35_shear{i}',tol=0.04)
for i,(r,ang) in enumerate([(60,0.5),(100,0.5),(80,1.5),(120,0.5)]):
    h=r*math.sin(math.radians(ang))+r*r/(2*8495)
    mn('torn','Tornadoes and radar',17,f"A radar beam tilted {ang}° reaches range {r} km. Beam height above the radar = r·sinθ + r²/(2·8495), in km?",h,'km','Two terms: tilt and Earth curvature.','Convert the angle to radians in your calculator.',f"h = {r*math.sin(math.radians(ang)):.3f} + {r*r/(2*8495):.3f} = {h:.2f} km.",'Leaving out the curvature term.',f'v35_beam{i}',tol=0.04)
for i,(vo,vi) in enumerate([(50,30),(45,35),(60,20),(36,14)]):
    mn('torn','Tornadoes and radar',13,f"A velocity couplet shows {vo} kt away from the radar on one side and {vi} kt toward it on the other. What rotational velocity Vrot (kt)?",(vo+vi)/2,'kt','Rotation is half the velocity difference across the couplet.','Add the two speeds and halve.',f"Vrot = ({vo}+{vi})/2 = {(vo+vi)/2:g} kt.",'Subtracting the speeds.',f'v35_vrot{i}',tol=0.01)
for i,(d,sp) in enumerate([(90,40),(60,30),(150,45),(45,15)]):
    t=d/sp*60
    mn('tstorm','Severe thunderstorms',11,f"A warned storm is {d} miles away and moves toward you at {sp} mph. How many minutes until it arrives?",t,'min','Time = distance ÷ speed.','Multiply the hours by 60.',f"{d}/{sp} h = {t:.0f} min.",'Leaving the answer in hours.',f'v35_eta{i}',tol=0.01)
for i,(phi,dp,dn) in enumerate([(40,4,100),(35,6,200),(45,2,50)]):
    f=2*7.292e-5*math.sin(math.radians(phi));vg=(dp*100/(dn*1000))/(1.2*f)
    mn('maps','Maps, station models, METAR',17,f"At latitude {phi}° the pressure falls {dp} hPa over {dn} km perpendicular to straight isobars. ρ = 1.2 kg/m³, Ω = 7.292×10⁻⁵ s⁻¹. Geostrophic wind Vg = (1/ρf)(Δp/Δn) in m/s?",vg,'m/s','f = 2Ω sin φ.','Change hPa to Pa and km to m.',f"f = {f:.3e}, Vg = {vg:.1f} m/s.",'Leaving the pressure in hPa.',f'v35_geo{i}',tol=0.04)
for i,(C_,iM,A) in enumerate([(0.5,40,12),(0.8,25,30),(0.3,60,5)]):
    Q=C_*iM*A/3.6
    mn('safety','Hazards and safety',16,f"Rational method: Q = C·i·A/3.6 gives m³/s when i is mm/h and A is km². With runoff coefficient C = {C_}, rainfall {iM} mm/h and a basin of {A} km², what peak flow (m³/s)?",Q,'m³/s','Multiply the three numbers, then divide by 3.6.','Units are built into the 3.6.',f"Q = {C_}×{iM}×{A}/3.6 = {Q:.1f} m³/s.",'Forgetting the 3.6.',f'v35_rat{i}',tol=0.03)
for i,(T,V_) in enumerate([(20,25),(0,15),(-10,30),(10,20)]):
    wc=35.74+0.6215*T*1.8+32-0  # placeholder replaced below
for i,(T,Vm) in enumerate([(20,25),(0,15),(10,30)]):
    wc=35.74+0.6215*T-35.75*Vm**0.16+0.4275*T*Vm**0.16
    mn('winter','Winter storms',15,f"Use WC = 35.74 + 0.6215T − 35.75V^0.16 + 0.4275T·V^0.16 (T in °F, V in mph). Wind chill for T = {T} °F and wind {Vm} mph, in °F?",wc,'°F','Compute V^0.16 once.','Then plug it into all three terms that contain V.',f"V^0.16 = {Vm**0.16:.3f}, WC = {wc:.1f} °F.",'Using °C.',f'v35_wc{i}',tol=0.05)
mc('upper','Upper air, soundings, CAPE',15,"A sounding has a surface-based inversion, a dry layer above and large CAPE aloft. What does this suggest for storm development?",["Storms may be suppressed until something lifts the capped layer, and then become explosive","Storms form immediately and stay weak","No storms can ever form","Only fog forms"],'A cap holds the energy back.','CIN is the barrier.','A strong cap (CIN) delays convection, but if it breaks, stored CAPE is released violently.','Thinking a cap means no storms.','v35_cap')
mc('tstorm','Severe thunderstorms',16,"A hodograph is long and curves clockwise with height, and storm-relative helicity is high. The favoured mode is…",["right-moving supercells","pulse storms","air-mass single cells only","freezing drizzle"],'Look at the turning and length.','Length = shear, curve = helicity.','Long, clockwise-curved hodographs favour right-moving supercells.','Picking multicell.','v35_hodo')
mc('torn','Tornadoes and radar',16,"A dual-pol radar shows a compact area of low correlation coefficient (CC) at the tip of a hook with strong rotation. This most likely means…",["lofted debris: a tornado is on the ground","large hail","ice crystals","clear air"],'CC measures how alike the targets are.','Debris varies wildly in shape.','Low CC at a rotation centre is a tornado debris signature.','Picking hail, which lowers CC in broader areas.','v35_tds')
mc('upper','Upper air, soundings, CAPE',16,"A skew-T has a warm nose between 850 and 750 mb (above 0 °C) and the surface is at −2 °C with a very shallow sub-freezing layer. The most likely precipitation at the surface is…",["freezing rain","ice pellets","snow","rain"],'Cold layer depth sets what happens next.','Shallow means no time to refreeze.','Drops melt in the warm nose, and the shallow cold layer cannot refreeze them before they land and freeze on contact.','Choosing ice pellets.','v35_fzra')
mc('tstorm','Severe thunderstorms',14,"Which pair of values raises the chance of tornadic supercells most?",["High low-level shear and a low LCL","Weak shear and a high LCL","No CAPE and high shear","Strong cap and dry air at the surface"],'Tornadoes like low cloud bases.','And lots of low-level rotation.','Low LCL heights and strong 0–1 km shear are classic tornado signals.','Choosing a high LCL.','v35_torn_ing')
mc('winds','Damaging winds',15,"A radar shows a bow echo with a rear-inflow notch. The expected hazard is…",["widespread straight-line wind damage","small hail only","a long-lived tornado","freezing rain"],'Bowing means the winds are racing ahead.','It is a derecho signature.','Bow echoes mark strong straight-line winds.','Calling it a tornado.','v35_bow')
mc('maps','Maps, station models, METAR',15,"A METAR reads 27015G32KT 3SM −TSRA BKN012CB OVC040 22/20 A2988 RMK TSB05. Which statement is correct?",["Light thunderstorm with rain, cumulonimbus at 1,200 ft, wind gusting to 32 kt","Heavy thunderstorm with rain, ceiling 12,000 ft, wind 27 kt","Light snow showers with a ceiling of 400 ft","Thunderstorm ended 5 minutes ago"],'− means light. CB is a cloud type.','012 is in hundreds of feet.','27015G32KT is from 270° at 15 kt gusting 32; −TSRA light thunderstorm with rain; BKN012CB broken at 1,200 ft with cumulonimbus.','Reading BKN012 as 12,000 ft.','v35_metar')
mc('upper','Upper air, soundings, CAPE',14,"On a skew-T, LFC is…",["the level where a lifted parcel first becomes warmer than its surroundings","the level where a parcel stops rising","the level of the surface","the freezing level"],'F = free.','After it, buoyancy lifts the parcel on its own.','LFC is the level of free convection.','Mixing LFC with EL.','v35_lfc')
if __name__=='__main__':
    json.dump({'new':V},open('src/audit_circ/c10.json','w',encoding='utf8'),ensure_ascii=False)
    json.dump({'new':M},open('src/audit_met/m8.json','w',encoding='utf8'),ensure_ascii=False)
    print(len(V),len(M))
