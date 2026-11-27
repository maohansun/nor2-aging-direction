* V03 NAND2 topology mirror V03ND_0048
.option numdgt=15
.temp 85
.param VDD=0.850000
.param L=65n
.param WN=260n
.param WP=260n
.include "/home/eda/EQCC_ROUTE_A_FINAL_26-34/07_raw_measure/g1/aged_PTM65_p_T85_t10_i02.lib"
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
Xg05 out n04 vdd vdd 0 v03_nand2
.tran 0.1p 17n 0 0.1p
.measure tran tphl TRIG v(in) VAL=0.425000 RISE=1 TARG v(out) VAL=0.425000 FALL=1
.measure tran tplh TRIG v(in) VAL=0.425000 FALL=1 TARG v(out) VAL=0.425000 RISE=1
.measure tran vin_min MIN v(in) FROM=0.5n TO=5.0n
.measure tran vin_max MAX v(in) FROM=0.5n TO=5.0n
.measure tran vout_min MIN v(out) FROM=0.5n TO=5.0n
.measure tran vout_max MAX v(out) FROM=0.5n TO=5.0n
* V03 run_id=V03ND_0048 family=ND config=L0S0 source_run_id=S1R000258 source_sha256=7b72942885445859d8a1c861171a3b73ffa48c91a9c59526bc0561bd03b7e03f acq_sha256=598950c87884f8a29361613318ca9af876dac3b73e1ade3fe3f0a3f8e44629e4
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
.measure tran v03_s05_a WHEN v(out)='VDD/2' FALL=1 TD=1n
.measure tran v03_s05_b WHEN v(out)='VDD/2' RISE=1 TD=9n
.save v(in) v(n01) v(n02) v(n03) v(n04) v(out)
* V03_INSTRUMENTATION_END
.end
