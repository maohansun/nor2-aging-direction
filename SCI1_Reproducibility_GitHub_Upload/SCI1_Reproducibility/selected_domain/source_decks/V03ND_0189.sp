* V03 NAND2 topology mirror V03ND_0189
.option numdgt=15
.temp 25
.param VDD=0.950000
.param L=45n
.param WN=180n
.param WP=180n
.include "/home/eda/EQCC_ROUTE_A_FINAL_26-34/07_raw_measure/g1/aged_PTM45_p_T25_t10_i02.lib"
Vdd vdd 0 VDD
Vin in 0 PULSE(0 VDD 1n 1p 1p 8n 18n)
.subckt v03_nand2 y a b vdd vss
Mp1 y a vdd vdd pmos W='WP' L='L'
Mp2 y b vdd vdd pmos W='WP' L='L'
Mn1 netn a vss vss nmos W='WN' L='L'
Mn2 y b netn vss nmos W='WN' L='L'
.ends v03_nand2


Xg01 n01 in vdd vdd 0 v03_nand2
Xg02 n02 n01 vdd vdd 0 v03_nand2
Xg03 n03 n02 vdd vdd 0 v03_nand2
Xg04 n04 n03 vdd vdd 0 v03_nand2
Xg05 n05 n04 vdd vdd 0 v03_nand2
Xg06 n06 n05 vdd vdd 0 v03_nand2
Xg07 n07 n06 vdd vdd 0 v03_nand2
Xg08 n08 n07 vdd vdd 0 v03_nand2
Xg09 n09 n08 vdd vdd 0 v03_nand2
Xg10 n10 n09 vdd vdd 0 v03_nand2
Xg11 n11 n10 vdd vdd 0 v03_nand2
Xg12 n12 n11 vdd vdd 0 v03_nand2
Xg13 n13 n12 vdd vdd 0 v03_nand2
Xg14 n14 n13 vdd vdd 0 v03_nand2
Xg15 out n14 vdd vdd 0 v03_nand2
.tran 0.1p 17n 0 0.1p
.measure tran tphl TRIG v(in) VAL=0.475000 RISE=1 TARG v(out) VAL=0.475000 FALL=1
.measure tran tplh TRIG v(in) VAL=0.475000 FALL=1 TARG v(out) VAL=0.475000 RISE=1
.measure tran vin_min MIN v(in) FROM=0.5n TO=5.0n
.measure tran vin_max MAX v(in) FROM=0.5n TO=5.0n
.measure tran vout_min MIN v(out) FROM=0.5n TO=5.0n
.measure tran vout_max MAX v(out) FROM=0.5n TO=5.0n
* V03 run_id=V03ND_0189 family=ND config=L0S0 source_run_id=S1R000966 source_sha256=28c03acbdc087d5bfd7539c5e94540c72f200590f36754a204804e0dd6a22c3b acq_sha256=598950c87884f8a29361613318ca9af876dac3b73e1ade3fe3f0a3f8e44629e4
* V03_INSTRUMENTATION_BEGIN
.measure tran v03_tin_r WHEN v(in)='VDD/2' RISE=1 TD=1n
.measure tran v03_tin_f WHEN v(in)='VDD/2' FALL=1 TD=9n
.measure tran v03_s01_a WHEN v(n01)='VDD/2' FALL=1 TD=1n
.measure tran v03_s01_b WHEN v(n01)='VDD/2' RISE=1 TD=9n
.measure tran v03_s02_a WHEN v(n02)='VDD/2' RISE=1 TD=1n
.measure tran v03_s02_b WHEN v(n02)='VDD/2' FALL=1 TD=9n
.measure tran v03_s03_a WHEN v(n03)='VDD/2' FALL=1 TD=1n
.measure tran v03_s03_b WHEN v(n03)='VDD/2' RISE=1 TD=9n
.measure tran v03_s04_a WHEN v(n04)='VDD/2' RISE=1 TD=1n
.measure tran v03_s04_b WHEN v(n04)='VDD/2' FALL=1 TD=9n
.measure tran v03_s05_a WHEN v(n05)='VDD/2' FALL=1 TD=1n
.measure tran v03_s05_b WHEN v(n05)='VDD/2' RISE=1 TD=9n
.measure tran v03_s06_a WHEN v(n06)='VDD/2' RISE=1 TD=1n
.measure tran v03_s06_b WHEN v(n06)='VDD/2' FALL=1 TD=9n
.measure tran v03_s07_a WHEN v(n07)='VDD/2' FALL=1 TD=1n
.measure tran v03_s07_b WHEN v(n07)='VDD/2' RISE=1 TD=9n
.measure tran v03_s08_a WHEN v(n08)='VDD/2' RISE=1 TD=1n
.measure tran v03_s08_b WHEN v(n08)='VDD/2' FALL=1 TD=9n
.measure tran v03_s09_a WHEN v(n09)='VDD/2' FALL=1 TD=1n
.measure tran v03_s09_b WHEN v(n09)='VDD/2' RISE=1 TD=9n
.measure tran v03_s10_a WHEN v(n10)='VDD/2' RISE=1 TD=1n
.measure tran v03_s10_b WHEN v(n10)='VDD/2' FALL=1 TD=9n
.measure tran v03_s11_a WHEN v(n11)='VDD/2' FALL=1 TD=1n
.measure tran v03_s11_b WHEN v(n11)='VDD/2' RISE=1 TD=9n
.measure tran v03_s12_a WHEN v(n12)='VDD/2' RISE=1 TD=1n
.measure tran v03_s12_b WHEN v(n12)='VDD/2' FALL=1 TD=9n
.measure tran v03_s13_a WHEN v(n13)='VDD/2' FALL=1 TD=1n
.measure tran v03_s13_b WHEN v(n13)='VDD/2' RISE=1 TD=9n
.measure tran v03_s14_a WHEN v(n14)='VDD/2' RISE=1 TD=1n
.measure tran v03_s14_b WHEN v(n14)='VDD/2' FALL=1 TD=9n
.measure tran v03_s15_a WHEN v(out)='VDD/2' FALL=1 TD=1n
.measure tran v03_s15_b WHEN v(out)='VDD/2' RISE=1 TD=9n
.save v(in) v(n01) v(n02) v(n03) v(n04) v(n05) v(n06) v(n07) v(n08) v(n09) v(n10) v(n11) v(n12) v(n13) v(n14) v(out)
* V03_INSTRUMENTATION_END
.end
