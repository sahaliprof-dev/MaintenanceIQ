# Compléments des pages anglaises (23/12/2026) : réponse courte en tête de chaque guide, sections approfondies, calculateurs anglais.
# COURT[slug] : réponse courte. GUIDE_PLUS / METHOD_PLUS[slug] : sections ajoutées avant la FAQ, questions, sources, liens.
MAJ_DATE = "2026-12-23"

COURT = {
"pump-cavitation": "A pump that sounds as if it is pumping gravel is usually cavitating: the suction side is starved, vapour bubbles form and collapse on the impeller. Stop it, then check the suction strainer, the suction valve, the liquid level and any air leak on the suction side, in that order.",
"noisy-bearing": "A whistle usually means lack of grease; a rumble means the raceways are already damaged; knocking with strong heat means failure is close. Grease a whistling bearing with the specified quantity, plan the replacement of a rumbling one, and stop a knocking one quickly.",
"electric-motor-overheating": "Most overheating motors have dirty cooling fins, too much mechanical load, a hot room, or a supply problem (low voltage, voltage unbalance or a weak phase). Stop and lock out, clean the fins and fan cover, then have the current measured on all three phases and compared with the nameplate.",
"generator-will-not-start": "Check the battery first: a flat battery or corroded terminals is the usual reason a standby generator does not start. Then look at the fuel (water, clogged filters), the coolant level and the transfer switch.",
"compressor-runs-constantly": "If the compressor runs while nobody is using air, the network is leaking. Listen with the workshop stopped, put soapy water on fittings and hoses, check that automatic drains are not stuck open, and repair the biggest leaks first.",
"air-conditioner-not-cooling": "Start with the free checks: cooling mode and set point, clean indoor filters, and an outdoor unit that is clear, clean and with its fan running. If it still does not cool, a refrigerant leak is possible and needs a certified technician.",
"reading-a-vibration-spectrum": "Read the peaks as multiples of running speed: a dominant 1× peak suggests unbalance, strong 1× and 2× with high axial vibration suggests misalignment, many harmonics suggest looseness, and non-synchronous peaks point to a bearing.",
"air-conditioner-leaking-water": "Water under the indoor unit nearly always comes from a blocked condensate drain. Switch the unit off, clean the filters, clear the drain pipe, then check the condensate pump, the slope of the pipe and the level of the unit.",
"rcd-keeps-tripping": "Unplug everything, switch off the breakers behind the RCD, reset it, then switch the breakers back on one by one. The one that trips the RCD feeds the faulty circuit; plug its appliances back in one at a time to find the culprit.",
"pump-will-not-prime": "A pump that will not prime, or loses its prime, is either not full of liquid or drawing air. Stop it, fill the casing and suction line completely, then check the foot valve and every joint on the suction side.",
"motor-hums-but-will-not-start": "A motor that hums without turning is usually missing a phase (three-phase) or has a failed capacitor (single-phase). Switch it off at once, because the winding overheats within seconds, then separate an electrical fault from a jammed load by turning the uncoupled shaft by hand.",
"motor-keeps-tripping": "Do not keep resetting it. A motor that trips repeatedly has damp insulation, too much mechanical load, a lost phase or a wrongly set overload relay. Note which device tripped, then have insulation and phase currents checked by a qualified person.",
"compressed-air-leaks": "Find leaks with production stopped: listen, then confirm with soapy water on couplers, hoses and drains. Tag, rank by size and repair the largest first. The time the network takes to lose pressure shows whether you are improving.",
"cold-room-temperature-rising": "Look at the condenser first: a dirty condenser or a stopped condenser fan is the most common reason a cold room slowly warms up. Then check door seals and the defrost. A refrigerant shortage comes last and is a job for a certified technician.",
"conveyor-belt-tracking-off-centre": "Watch the belt empty, then loaded. If it drifts empty, suspect idlers out of square, a dirty pulley or the splice; if it drifts only when loaded, the material is landing off-centre. Clean and re-centre before adjusting any tension.",
"belt-squealing-or-slipping": "A squeal at start-up usually means the belt is too loose or glazed. Lock out, check tension and pulley alignment, look for a soft foot under the motor, and replace worn belts as a complete set.",
"circuit-breaker-keeps-tripping": "If the breaker trips after a while, the circuit is probably overloaded; if it trips instantly, suspect a short circuit. Unplug everything, reset once, then reconnect appliances one at a time. If it trips with nothing connected, call an electrician.",
}

GUIDE_PLUS = {
"electric-motor-overheating": {
 "related": ["motor-keeps-tripping", "motor-hums-but-will-not-start", "noisy-bearing", "belt-squealing-or-slipping"],
 "sections": [
  ("How hot is too hot for an electric motor?",
   "<p>The limit is set by the winding insulation class on the nameplate, not by what your hand can stand. A modern motor can be too hot to touch and still be within its limits. These are maximum <strong>winding</strong> temperatures; the frame is cooler than the winding.</p>"
   "<div class=\"tw\"><table><thead><tr><th>Insulation class</th><th>Maximum winding temperature</th><th>Rise allowed at 40 °C ambient (service factor 1.0)</th></tr></thead><tbody>"
   "<tr><td>A</td><td>105 °C (221 °F)</td><td>60 °C</td></tr><tr><td>B</td><td>130 °C (266 °F)</td><td>80 °C</td></tr><tr><td>F</td><td>155 °C (311 °F)</td><td>105 °C</td></tr><tr><td>H</td><td>180 °C (356 °F)</td><td>125 °C</td></tr></tbody></table></div>"
   "<p>A common rule of thumb: every 10 °C above the rated temperature halves the life of the insulation. That is why a small, permanent overheating matters more than one hot afternoon.</p>"),
  ("What the pattern tells you",
   "<div class=\"tw\"><table><thead><tr><th>What you see</th><th>Look first at</th></tr></thead><tbody>"
   "<tr><td>Hot all over, normal current</td><td>Cooling: fins, fan, fan cover, room temperature</td></tr>"
   "<tr><td>Hot all over, high current on all three phases</td><td>Mechanical overload on the driven machine, or low voltage</td></tr>"
   "<tr><td>Hot, with one phase different from the others</td><td>Voltage unbalance, loose terminal, worn contactor</td></tr>"
   "<tr><td>Hot at one end only</td><td>The bearing at that end: lack of grease, too much grease, misalignment</td></tr>"
   "<tr><td>Hot only at low speed on a variable speed drive</td><td>The shaft-mounted fan turns too slowly to cool the motor: consider forced ventilation</td></tr>"
   "<tr><td>Hot after many starts</td><td>Too many starts per hour: every start draws several times the rated current</td></tr></tbody></table></div>"),
  ("Voltage unbalance: a small number with a big effect",
   "<p>Unbalance (%) = 100 × largest deviation from the average voltage ÷ average voltage. The extra temperature rise is roughly 2 × (unbalance %)². At 2% unbalance, a motor with a 100 °C rise runs about 8 °C hotter.</p>"
   "<p>The usual recommendation is to stay at or below 1% at the motor terminals. Work yours out with the <a href=\"/en/calculators/voltage-unbalance/\">voltage unbalance calculator</a>, and check the expected current with the <a href=\"/en/calculators/motor-full-load-current/\">motor current calculator</a>.</p>"),
 ],
 "faq": [
  ("Can I keep running a motor that is too hot?", "Only for as long as it takes to stop safely. If you smell hot varnish, see smoke, or the overload relay trips, stop and find the cause before restarting: each restart adds heat to a winding that is already damaged."),
  ("Is it normal for a motor to be too hot to touch?", "It can be. A class F motor may have a frame well above what a hand can stand and still be within its rating. Use an infrared thermometer at the same spot every time and watch the trend."),
 ],
 "sources": [("U.S. Department of Energy, Eliminate Voltage Unbalance (motor systems tip sheet)", "https://www.nrel.gov/docs/fy00osti/27832.pdf"),
             ("NEMA, motor standards compared with IEC (insulation classes)", "https://www.nema.org/docs/default-source/motor-and-generator-guides-and-resources-library/8-nema-motor-standards-vs-iec-motor-standards-v2.pdf")]},
}

METHOD_PLUS = {
"mtbf-mttr-availability": {
 "sections": [
  ("What a better MTBF or MTTR is worth",
   "<p>Halving repair time gives the same availability as doubling the time between failures, and it is often quicker to achieve. Same pump, five situations:</p>"
   "<div class=\"tw\"><table><thead><tr><th>MTBF</th><th>MTTR</th><th>Availability</th></tr></thead><tbody>"
   "<tr><td>250 h</td><td>10 h</td><td>96.2%</td></tr><tr><td>500 h</td><td>24 h</td><td>95.4%</td></tr><tr><td>500 h</td><td>10 h</td><td>98.0%</td></tr><tr><td>500 h</td><td>5 h</td><td>99.0%</td></tr><tr><td>1,000 h</td><td>10 h</td><td>99.0%</td></tr></tbody></table></div>"),
  ("Availability translated into hours lost",
   "<p>For a machine that should run all year round (8,760 hours):</p>"
   "<div class=\"tw\"><table><thead><tr><th>Availability</th><th>Downtime per year</th></tr></thead><tbody><tr><td>95%</td><td>438 h (about 18 days)</td></tr><tr><td>98%</td><td>175 h (about 7 days)</td></tr><tr><td>99%</td><td>88 h (under 4 days)</td></tr><tr><td>99.9%</td><td>8.8 h</td></tr></tbody></table></div>"
   "<p>Turn those hours into money with the <a href=\"/en/downtime-cost-calculator/\">downtime cost calculator</a>.</p>"),
  ("MTBF, MTTF, MTTR: which one to use",
   "<ul><li><strong>MTBF</strong> is for things you repair: a pump, a conveyor, a compressor.</li><li><strong>MTTF</strong> (mean time to failure) is for things you replace: a lamp, a sealed bearing, a fuse.</li><li><strong>MTTR</strong> can mean repair, recovery or response. Write down which one you use, and whether waiting for the part is included: that wait is often most of the downtime.</li></ul>"),
  ("Mistakes that make the figures useless",
   "<ul><li>Counting planned stops as failures.</li><li>Averaging machines that have nothing in common.</li><li>Drawing conclusions from two or three failures: with so few events the average jumps around.</li><li>Changing the definition from one month to the next.</li></ul>"),
 ],
 "calc": '<div class="card"><strong>Do the maths on your own machine</strong><br>Hours, failures, downtime: the <a href="/en/calculators/mtbf-mttr-availability/">free MTBF and MTTR calculator</a> gives all three figures and the chance of getting through the next week without a failure.</div>',
 "faq": [("Does an MTBF of 500 hours mean the machine will run 500 hours?", "No. If failures happen at random, the chance of running for a full MTBF without a failure is only about 37%. Over one week (168 hours) with an MTBF of 500 hours, it is about 71%."),
         ("Is a high MTTR always the technician’s fault?", "Rarely. Look at the breakdown of the time: waiting to be told, finding the cause, waiting for the part, the repair itself, the restart. The part is often the longest step.")]},
"p-f-curve": {
 "sections": [
  ("Worked example: setting an inspection interval",
   "<p>Rule: interval = P-F interval ÷ 2 at most, and shorter if one missed check would be serious. The P-F values below are illustrations; replace them with your own history.</p>"
   "<div class=\"tw\"><table><thead><tr><th>Defect and how you detect it</th><th>P-F interval (illustration)</th><th>Longest sensible interval</th></tr></thead><tbody>"
   "<tr><td>Bearing, vibration reading</td><td>6 weeks</td><td>3 weeks</td></tr><tr><td>Bearing, audible noise</td><td>1 week</td><td>3 days</td></tr><tr><td>Bearing, heat to the touch</td><td>1 day</td><td>Too short to plan around</td></tr><tr><td>Drive belt, visual wear</td><td>8 weeks</td><td>4 weeks</td></tr></tbody></table></div>"
   "<p>The same bearing appears three times on purpose. The earlier the technique detects the defect, the longer the interval and the more time you have to order the part.</p>"),
  ("When the P-F curve does not help",
   "<p>Some failures give no usable warning: a lightning strike, a blown electronic board, an operating error. For those, inspection does not help; use protection, a spare on the shelf or a redundant machine instead.</p>"),
 ],
 "faq": [("What is the difference between P and F?", "P is the first moment a defect can be detected. F is the moment the machine no longer does its job. The time between the two is your window to act.")]},
"lockout-tagout": {
 "sections": [
  ("Lockout or tagout: what is the difference?",
   "<div class=\"tw\"><table><thead><tr><th></th><th>Lockout</th><th>Tagout</th></tr></thead><tbody><tr><td>What it is</td><td>A physical lock on the energy-isolating device</td><td>A warning tag on the energy-isolating device</td></tr><tr><td>What it does</td><td>Prevents the device from being operated</td><td>Tells people not to operate it</td></tr><tr><td>When to use it</td><td>Whenever the device can be locked</td><td>Together with the lock; alone only where locking is impossible and the rules allow it</td></tr></tbody></table></div>"),
  ("What the OSHA standard asks for (United States)",
   "<p>In the United States, 29 CFR 1910.147 requires an energy control programme: written procedures, employee training and periodic inspections. Two points are often missed:</p>"
   "<ul><li>Push buttons, selector switches and other control circuits are <strong>not</strong> energy-isolating devices.</li><li>Each procedure must be inspected at least once a year.</li></ul><p>Other countries have their own rules, and in France electrical work also requires an authorisation. Always apply the rules of your site and country.</p>"),
  ("Lockout checklist to copy",
   "<ol><li>List every energy source of the machine: electricity, air, hydraulics, steam, gravity, springs, heat.</li><li>Warn everyone affected.</li><li>Stop the machine normally.</li><li>Isolate each source at its isolating device.</li><li>Fit your own lock and tag; keep the only key.</li><li>Release or block stored energy.</li><li>Verify: test for zero voltage, zero pressure, and try to start.</li><li>Do the work.</li><li>Clear tools and people, refit guards, remove your own lock, tell everyone, restart.</li></ol>"),
 ],
 "faq": [("Who may remove a lock?", "The person who fitted it. If that person has left the site, follow the written procedure of your site: check they are really absent, that nobody is exposed, and tell them before they return."),
         ("Is pressing the emergency stop a lockout?", "No. An emergency stop acts on the control circuit. It does not isolate the energy and anyone can release it.")],
 "sources": [("OSHA, 29 CFR 1910.147, The control of hazardous energy", "https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147"),
             ("OSHA, periodic inspections of energy control procedures", "https://www.osha.gov/etools/lockout-tagout/hot-topics/energy-control-program/periodic-inspections")]},
"preventive-maintenance-plan": {
 "sections": [
  ("Preventive maintenance plan: an example to copy",
   "<p>Illustration for a small workshop. Intervals are starting points: the manufacturer’s manual always takes priority.</p>"
   "<div class=\"tw\"><table><thead><tr><th>Machine (class)</th><th>Task</th><th>Expected value</th><th>Interval</th><th>Who</th></tr></thead><tbody>"
   "<tr><td>Transfer pump (A)</td><td>Listen, check seal and bearing temperature</td><td>No drip, usual temperature</td><td>Weekly</td><td>Operator</td></tr>"
   "<tr><td>Transfer pump (A)</td><td>Vibration reading, same points</td><td>Close to baseline</td><td>Every 2 weeks</td><td>Maintenance</td></tr>"
   "<tr><td>Air compressor (A)</td><td>Drain condensate, check oil level</td><td>Level between marks</td><td>Weekly</td><td>Operator</td></tr>"
   "<tr><td>Air compressor (A)</td><td>Clean cooler, replace filters</td><td>As per manual</td><td>Running hours in the manual</td><td>Maintenance</td></tr>"
   "<tr><td>Standby generator (A)</td><td>Run under load, check battery</td><td>Starts first time</td><td>Monthly</td><td>Maintenance</td></tr>"
   "<tr><td>Belt conveyor (B)</td><td>Tracking, idlers, belt splice</td><td>Belt centred</td><td>Every 2 weeks</td><td>Operator</td></tr>"
   "<tr><td>Extractor fan (C)</td><td>Clean blades, check belt</td><td>No build-up, no vibration</td><td>Every 3 months</td><td>Maintenance</td></tr></tbody></table></div>"),
  ("How to know the plan works",
   "<p>Follow two numbers each month: the share of planned tasks actually done, and the number of breakdowns on class A machines. If tasks are done but breakdowns do not fall, the plan is checking the wrong things. The <a href=\"/en/methods/mtbf-mttr-availability/\">MTBF</a> of each critical machine shows the trend.</p>"),
 ],
 "faq": [("What is the difference between preventive and predictive maintenance?", "Preventive maintenance acts on a schedule. Predictive and condition-based maintenance act on measured signs of wear. A good small-site plan mixes both: a schedule for greasing and filters, readings for critical machines.")]},
}

_IN = [("w", "")]
CALCS_EN = [
{"fr": "mtbf-mttr-disponibilite", "slug": "mtbf-mttr-availability", "title": "MTBF and MTTR calculator with availability", "h1": "MTBF, MTTR and availability calculator",
 "desc": "Free MTBF and MTTR calculator: enter hours, failures and downtime to get availability and the chance of a failure-free week. Formulas included.",
 "intro": "Enter the period you want to look at, the number of failures and the total downtime. You get the mean time between failures (MTBF), the mean time to repair (MTTR) and the availability.",
 "fields": [("t", "Scheduled running time over the period (h)", 720, "any"), ("n", "Number of failures", 3, "1"), ("a", "Total downtime caused by failures (h)", 12, "any")],
 "js": "if(v.n<=0)return '<p class=\"res\">No failure: MTBF is above '+f(v.t,0)+' h and availability is 100%.</p>';if(v.a>=v.t)return '<p>Downtime must be lower than the scheduled running time.</p>';var b=(v.t-v.a)/v.n,m=v.a/v.n,d=b/(b+m)*100,w=Math.exp(-168/b)*100;return '<p class=\"res\">MTBF ≈ <strong>'+f(b,0)+' h</strong> · MTTR ≈ <strong>'+f(m,1)+' h</strong> · Availability ≈ <strong>'+f(d,1)+'%</strong></p><p class=\"muted\">Chance of running 168 hours without a failure: about '+f(w,0)+'%, if failures happen at random.</p>';",
 "formule": "MTBF = (scheduled time − downtime) ÷ failures. MTTR = downtime ÷ failures. Availability = MTBF ÷ (MTBF + MTTR).",
 "exemple": "720 h scheduled, 3 failures, 12 h of downtime: MTBF = 708 ÷ 3 = 236 h, MTTR = 12 ÷ 3 = 4 h, availability = 236 ÷ 240 ≈ 98.3%.",
 "faq": [("Should planned stops be counted?", "No. Only downtime caused by failures goes into this calculation. Track planned maintenance separately."), ("How many failures do I need for a useful MTBF?", "The more the better. With two or three failures the figure is only a hint; look at the trend over several months.")],
 "see": '<a href="/en/methods/mtbf-mttr-availability/">MTBF, MTTR and availability explained</a>'},
{"fr": "intensite-moteur-triphase", "slug": "motor-full-load-current", "title": "Three-phase motor full load current calculator", "h1": "Three-phase motor full load current calculator",
 "desc": "Free calculator for the full load current of a three-phase motor from its power in kW or hp, voltage, power factor and efficiency. Formula and example.",
 "intro": "Use it when the nameplate cannot be read, or to judge a clamp meter reading. When the nameplate is legible, its value is the reference.",
 "fields": [("p", "Rated output power", 7.5, "any"), ("k", "Unit", [("1", "kW"), ("0.7457", "hp")]), ("u", "Line-to-line voltage (V)", 400, "any"), ("c", "Power factor", 0.85, "0.01"), ("r", "Efficiency (%)", 89, "any")],
 "js": "var I=v.p*v.k*1000/(Math.sqrt(3)*v.u*v.c*(v.r/100));if(!isFinite(I))return '<p>Enter a voltage, power factor and efficiency above zero.</p>';return '<p class=\"res\">Full load current ≈ <strong>'+f(I,1)+' A</strong> per phase</p><p class=\"muted\">A reading well above this at normal load deserves an investigation: overload, low voltage or phase unbalance.</p>';",
 "formule": "I = P × 1000 ÷ (√3 × U × power factor × efficiency), with P in kW (1 hp = 0.7457 kW).",
 "exemple": "7.5 kW at 400 V, power factor 0.85, efficiency 89%: I = 7,500 ÷ (1.732 × 400 × 0.85 × 0.89) ≈ 14.3 A. A 10 hp motor at 460 V, 0.85 and 90%: about 12.2 A.",
 "faq": [("Can I use this value to size cables or protection?", "No. Use the tables of the electrical code that applies in your country and the nameplate, with a qualified electrician."), ("Why is the measured current lower?", "The motor is probably not fully loaded. Current falls with load, though not in proportion: even an unloaded motor draws a significant magnetising current.")],
 "see": '<a href="/en/guides/electric-motor-overheating/">Electric motor overheating: causes and how to fix it</a>'},
{"fr": "desequilibre-tension", "slug": "voltage-unbalance", "title": "Voltage unbalance calculator for motors", "h1": "Voltage unbalance calculator",
 "desc": "Enter three line-to-line voltages to get the voltage unbalance in percent and the extra heating it causes in a three-phase motor. NEMA formula.",
 "intro": "Have the three line-to-line voltages measured at the motor terminals, under load, by a qualified person. The calculator gives the unbalance as defined by NEMA and an estimate of the extra heating.",
 "fields": [("a", "Voltage L1–L2 (V)", 400, "any"), ("b", "Voltage L2–L3 (V)", 392, "any"), ("c", "Voltage L3–L1 (V)", 408, "any")],
 "js": "var m=(v.a+v.b+v.c)/3;if(!(m>0))return '<p>Enter the three voltages.</p>';var u=Math.max(Math.abs(v.a-m),Math.abs(v.b-m),Math.abs(v.c-m))/m*100;var e=u<=1?'Within the usual 1% recommendation.':(u<=5?'Above the 1% recommendation: the motor must be derated and the cause found.':'Above 5%: do not run the motor, find the cause first.');return '<p class=\"res\">Unbalance ≈ <strong>'+f(u,1)+'%</strong></p><p>'+e+(u<=5?' Extra temperature rise: about '+f(2*u*u,1)+'%.':'')+'</p>';",
 "formule": "Unbalance (%) = 100 × largest deviation from the average ÷ average. Extra temperature rise (%) ≈ 2 × (unbalance %)².",
 "exemple": "400 V, 392 V and 408 V: average 400 V, largest deviation 8 V, unbalance 2.0%. The temperature rise increases by about 8%.",
 "faq": [("What causes voltage unbalance?", "Single-phase loads badly shared between phases, a loose or oxidised connection, a blown capacitor fuse, or a fault on the utility side."), ("Is current unbalance the same thing?", "No. A small voltage unbalance produces a much larger current unbalance. That is why it heats the winding so much.")],
 "see": '<a href="/en/guides/electric-motor-overheating/">Electric motor overheating: causes and how to fix it</a>'},
{"fr": "quantite-graisse-roulement", "slug": "bearing-grease-quantity", "title": "Bearing grease quantity calculator", "h1": "Bearing grease quantity calculator",
 "desc": "How much grease does a bearing need? Free calculator from outside diameter and width, with the effect of temperature on the greasing interval.",
 "intro": "Too much grease heats a bearing as surely as too little. This common formula gives the quantity to add at each regreasing from the outside diameter and width of the bearing.",
 "fields": [("d", "Outside diameter D (mm)", 100, "any"), ("b", "Width B (mm)", 25, "any"), ("t", "Bearing operating temperature (°C)", 70, "any")],
 "js": "var g=0.005*v.d*v.b,k=v.t>70?Math.pow(0.5,(v.t-70)/15):1;return '<p class=\"res\">Quantity per regreasing ≈ <strong>'+f(g,1)+' g</strong> ('+f(g/28.35,2)+' oz)</p><p>'+(k<1?'At '+f(v.t,0)+' °C, multiply the interval given for 70 °C by about <strong>'+f(k,2)+'</strong>.':'Up to 70 °C, keep the interval given by the manufacturer.')+'</p><p class=\"muted\">Weigh ten strokes of your grease gun to know what one stroke delivers.</p>';",
 "formule": "Quantity (g) = 0.005 × D × B, in millimetres. Above 70 °C, the interval is halved for about every 15 °C.",
 "exemple": "Bearing 6309 (D = 100 mm, B = 25 mm): 0.005 × 100 × 25 = 12.5 g. At 85 °C, the interval planned for 70 °C is halved.",
 "faq": [("Where do I find D and B?", "In the manufacturer’s catalogue, from the reference engraved on the bearing."), ("Do sealed bearings need grease?", "No. Bearings with a 2RS or 2Z suffix are greased for life: they are replaced, not regreased.")],
 "see": '<a href="/en/methods/machine-lubrication/">Machine lubrication: a simple method</a>'},
{"fr": "criticite-amdec", "slug": "fmea-rpn", "title": "FMEA RPN calculator: severity, occurrence", "h1": "FMEA risk priority number (RPN) calculator",
 "desc": "Free RPN calculator for FMEA: severity × occurrence × detection, with a reminder of when severity alone decides the priority.",
 "intro": "FMEA ranks the possible failures of a machine so that the worst are dealt with first. Score each failure mode from 1 to 10 on three criteria, then compare the results.",
 "fields": [("g", "Severity (1 to 10)", 8, "1"), ("o", "Occurrence (1 to 10)", 4, "1"), ("d", "Detection (1 to 10, 10 = undetectable)", 5, "1")],
 "js": "if([v.g,v.o,v.d].some(function(x){return x<1||x>10}))return '<p>Each score goes from 1 to 10.</p>';var c=v.g*v.o*v.d;return '<p class=\"res\">RPN = <strong>'+f(c,0)+'</strong> out of 1,000</p><p>'+(v.g>=9?'<strong>Treat first</strong>: with a severity of '+v.g+', the RPN does not matter.':(c>=100?'<strong>Priority</strong> with the commonly used threshold of 100 (set your own).':'Below the commonly used threshold of 100: keep an eye on it and compare with the other failure modes.'))+'</p>';",
 "formule": "RPN = severity × occurrence × detection, from 1 to 1,000.",
 "exemple": "Borehole pump bearing: severity 8, occurrence 4, detection 5, so RPN = 160. A monthly vibration reading would improve detection to 2 and bring the RPN down to 64.",
 "faq": [("How do I score detection?", "1 means the failure will certainly be noticed before it happens, 10 means nothing will show until it breaks. A regular check lowers the score."), ("Is a high RPN always more urgent?", "No. Severity 10 with an RPN of 60 comes before severity 4 with an RPN of 120, because it can injure someone.")],
 "see": '<a href="/en/methods/root-cause-analysis/">Root cause analysis: the 5 Whys method</a>'},
{"fr": "convertisseur-pression", "slug": "pressure-converter", "title": "Pressure converter: bar, psi, kPa, head", "h1": "Pressure converter: bar, psi, kPa, MPa, metres of water",
 "desc": "Convert pressure between bar, psi, kPa, MPa, metres and feet of water head, to read a gauge or a pump data sheet.",
 "intro": "Gauges and manuals mix units: bar in Europe, psi on American equipment, metres or feet of head for pumps. Enter one value to get them all.",
 "fields": [("x", "Value", 6, "any"), ("u", "Unit", [("1", "bar"), ("0.0689476", "psi"), ("0.01", "kPa"), ("10", "MPa"), ("0.0980665", "metres of water"), ("0.0298907", "feet of water")])],
 "js": "var b=v.x*v.u,r=[['bar',b,3],['psi',b/0.0689476,1],['kPa',b*100,1],['MPa',b/10,3],['metres of water',b/0.0980665,2],['feet of water',b/0.0298907,1]];return '<div class=\"tw\"><table><tbody>'+r.map(function(x){return '<tr><td>'+x[0]+'</td><td><strong>'+f(x[1],x[2])+'</strong></td></tr>'}).join('')+'</tbody></table></div>';",
 "formule": "1 bar = 100 kPa = 0.1 MPa ≈ 14.504 psi ≈ 10.197 m of water ≈ 33.46 ft of water.",
 "exemple": "A compressor set at 6 bar works at about 87 psi. A pump with 30 m of head gives about 2.9 bar.",
 "faq": [("Gauge or absolute pressure?", "An ordinary gauge reads 0 in open air: that is gauge pressure. Absolute pressure adds about 1 bar (14.5 psi)."), ("Why is pump head given in metres or feet?", "Because a centrifugal pump lifts any liquid to the same height. The pressure depends on the density; the head does not.")],
 "see": '<a href="/en/guides/pump-cavitation/">Pump making a gravel noise: cavitation</a>'},
{"fr": "duree-de-vie-roulement", "slug": "bearing-life-l10", "title": "Bearing life calculator (L10, ISO 281)", "h1": "Bearing life calculator: L10 in hours (ISO 281)",
 "desc": "Free L10 bearing life calculator for ball and roller bearings: dynamic rating C, load P, speed and reliability. Result in hours and years of running.",
 "intro": "L10 is the life that 90% of identical bearings reach or exceed under the same conditions. Enter the basic dynamic load rating C from the catalogue, the load actually applied and the speed: you get the life in hours and in years of running.",
 "fields": [("t", "Bearing type", [("3", "Ball bearing (60, 62, 63 series…)"), ("3.333333", "Roller bearing (cylindrical, tapered, spherical)")]),
            ("c", "Basic dynamic load rating C, from the catalogue (kN)", 14.8, "any"), ("p", "Equivalent load P on the bearing (kN)", 1.5, "any"),
            ("n", "Speed (rpm)", 1500, "any"), ("h", "Running hours per year (8 h × 220 days ≈ 1,760 h; 24/7 = 8,760 h)", 1760, "any"),
            ("r", "Required reliability", [("1", "90% (L10, the catalogue value)"), ("0.64", "95%"), ("0.55", "96%"), ("0.47", "97%"), ("0.37", "98%"), ("0.25", "99%")])],
 "js": "var bi=v.t<3.1,L=Math.pow(v.c/v.p,v.t),Lh=L*1e6/(60*v.n),La=Lh*v.r,an=La/v.h,R={'1':'90','0.64':'95','0.55':'96','0.47':'97','0.37':'98','0.25':'99'}[String(v.r)]||'90',km=bi?0.01:0.02,dur=an>=100?'over 100 years':'about '+(an>=1?f(an,1)+' years':f(an*12,0)+' months');var s='<p class=\"res\">Bearing life ≈ <strong>'+f(La,0)+' h</strong> of running</p><ul><li>That is <strong>'+dur+'</strong> at '+f(v.h,0)+' h a year</li><li>At '+R+'% reliability: '+(v.r<1?R+' bearings out of 100 exceed this life; the L10 life (90%) is '+f(Lh,0)+' h':'9 bearings out of 10 exceed this life, 1 in 10 fails earlier')+'</li><li>In revolutions: '+f(L,0)+' million (C / P = '+f(v.c/v.p,2)+')</li></ul><p>If the load rises by 20%, the life drops by about <strong>'+f((1-Math.pow(1/1.2,v.t))*100,0)+'%</strong>. If it doubles, the life is divided by '+f(Math.pow(2,v.t),0)+'.</p>';if(v.p<km*v.c)s+='<p><strong>Very light load</strong>: P is below '+(bi?'1%':'2%')+' of C. The rolling elements may skid instead of rolling and damage the raceways. Ask the bearing manufacturer.</p>';return s+'<p class=\"muted\">Calculated for good lubrication, clean conditions and correct mounting. In the field, grease, dirt or misalignment usually limit bearing life first.</p>';",
 "formule": "L10 = (C / P)<sup>p</sup> million revolutions, with p = 3 for ball bearings and p = 10/3 for roller bearings. In hours: L10h = 1,000,000 / (60 × n) × L10, n in rpm. Other reliability: Ln = a1 × L10h, with a1 = 0.64 at 95%, 0.55 at 96%, 0.47 at 97%, 0.37 at 98% and 0.25 at 99%.",
 "exemple": "Ball bearing with C = 14.8 kN, loaded at 1.5 kN, at 1,500 rpm. C / P = 9.87; L10 = 9.87³ ≈ 960 million revolutions; L10h = 1,000,000 / (60 × 1,500) × 960 ≈ 10,700 h, about 6 years at 1,760 h a year. At 99% reliability: 10,700 × 0.25 ≈ 2,700 h.",
 "faq": [("What does L10 mean?", "The life that 90% of a large group of identical bearings reach or exceed under the same conditions. The other 10% fail earlier from metal fatigue."), ("Where do I find C?", "In the manufacturer’s catalogue or website, from the reference engraved on the bearing, in kN."), ("Why does load matter so much?", "For a ball bearing, life varies with the cube of C / P: double the load and the life is divided by 8. An over-tensioned belt or an unbalanced rotor shortens bearing life sharply.")],
 "see": '<a href="/en/calculators/bearing-grease-quantity/">Bearing grease quantity calculator</a> · <a href="/en/methods/machine-lubrication/">Machine lubrication: a simple method</a>'},
]
del _IN

# ---- 28/12/2026 ----
COURT.update({
"bearing-hot-after-greasing": "A bearing that heats up right after greasing has usually been over-greased: the excess is churned and creates heat. Open the relief plug if there is one and watch the temperature; if it drops within a few hours, the surplus has been expelled. If it stays high, check grease compatibility and the bearing itself.",
"pump-mechanical-seal-leaking": "A mechanical seal should not drip continuously. Record the leak rate on every round, order the replacement seal straight away and fit it at the next planned shutdown, then remove the cause: dry running, abrasive particles or vibration from misalignment.",
})
