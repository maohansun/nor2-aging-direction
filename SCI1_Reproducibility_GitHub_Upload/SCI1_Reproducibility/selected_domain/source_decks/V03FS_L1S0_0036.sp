* SIM1 canonical NOR2 run_id=S1R000099 corner_id=S1C0033 node=PTM65 VDD=0.75 T=125 N=11 state=p_only model_sha256=1ead038b3d57deb2b5649ecdaaffd49a893d4479ec69050fc44163e74342a35b
.option numdgt=15
.temp 125
.param VDD=0.750000
.param L=65n
.param WN=130n
.param WP=520n
.include "/home/eda/EQCC_ROUTE_A_FINAL_26-34/07_raw_measure/g1/aged_PTM65_p_T125_t10_i02.lib"

Vdd vdd 0 VDD
Vin in 0 PULSE(0 VDD 1n 1p 1p 8n 18n)

.subckt nor2_Xg01 y a b vdd vss
MXg01Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg01Mp2 y b netp vdd pmos W='WP' L='L'
MXg01Mn1 y a vss vss nmos W='WN' L='L'
MXg01Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg01

.subckt nor2_Xg02 y a b vdd vss
MXg02Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg02Mp2 y b netp vdd pmos W='WP' L='L'
MXg02Mn1 y a vss vss nmos W='WN' L='L'
MXg02Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg02

.subckt nor2_Xg03 y a b vdd vss
MXg03Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg03Mp2 y b netp vdd pmos W='WP' L='L'
MXg03Mn1 y a vss vss nmos W='WN' L='L'
MXg03Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg03

.subckt nor2_Xg04 y a b vdd vss
MXg04Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg04Mp2 y b netp vdd pmos W='WP' L='L'
MXg04Mn1 y a vss vss nmos W='WN' L='L'
MXg04Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg04

.subckt nor2_Xg05 y a b vdd vss
MXg05Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg05Mp2 y b netp vdd pmos W='WP' L='L'
MXg05Mn1 y a vss vss nmos W='WN' L='L'
MXg05Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg05

.subckt nor2_Xg06 y a b vdd vss
MXg06Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg06Mp2 y b netp vdd pmos W='WP' L='L'
MXg06Mn1 y a vss vss nmos W='WN' L='L'
MXg06Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg06

.subckt nor2_Xg07 y a b vdd vss
MXg07Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg07Mp2 y b netp vdd pmos W='WP' L='L'
MXg07Mn1 y a vss vss nmos W='WN' L='L'
MXg07Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg07

.subckt nor2_Xg08 y a b vdd vss
MXg08Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg08Mp2 y b netp vdd pmos W='WP' L='L'
MXg08Mn1 y a vss vss nmos W='WN' L='L'
MXg08Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg08

.subckt nor2_Xg09 y a b vdd vss
MXg09Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg09Mp2 y b netp vdd pmos W='WP' L='L'
MXg09Mn1 y a vss vss nmos W='WN' L='L'
MXg09Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg09

.subckt nor2_Xg10 y a b vdd vss
MXg10Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg10Mp2 y b netp vdd pmos W='WP' L='L'
MXg10Mn1 y a vss vss nmos W='WN' L='L'
MXg10Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg10

.subckt nor2_Xg11 y a b vdd vss
MXg11Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg11Mp2 y b netp vdd pmos W='WP' L='L'
MXg11Mn1 y a vss vss nmos W='WN' L='L'
MXg11Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg11

Xg01 n01 in 0 vdd 0 nor2_Xg01
Xg02 n02 n01 0 vdd 0 nor2_Xg02
Xg03 n03 n02 0 vdd 0 nor2_Xg03
Xg04 n04 n03 0 vdd 0 nor2_Xg04
Xg05 n05 n04 0 vdd 0 nor2_Xg05
Xg06 n06 n05 0 vdd 0 nor2_Xg06
Xg07 n07 n06 0 vdd 0 nor2_Xg07
Xg08 n08 n07 0 vdd 0 nor2_Xg08
Xg09 n09 n08 0 vdd 0 nor2_Xg09
Xg10 n10 n09 0 vdd 0 nor2_Xg10
Xg11 out n10 0 vdd 0 nor2_Xg11
.tran 0.1p 17n 0 0.1p
.measure tran tphl TRIG v(in) VAL=0.375000 RISE=1 TARG v(out) VAL=0.375000 FALL=1
.measure tran tplh TRIG v(in) VAL=0.375000 FALL=1 TARG v(out) VAL=0.375000 RISE=1
.measure tran vin_min MIN v(in) FROM=0.5n TO=5.0n
.measure tran vin_max MAX v(in) FROM=0.5n TO=5.0n
.measure tran vout_min MIN v(out) FROM=0.5n TO=5.0n
.measure tran vout_max MAX v(out) FROM=0.5n TO=5.0n
.subckt v03_dut_dummy y a b vdd vss
Mp1 netp a vdd vdd pmos W='WP' L='L'
Mp2 y b netp vdd pmos W='WP' L='L'
Mn1 y a vss vss nmos W='WN' L='L'
Mn2 y b vss vss nmos W='WN' L='L'
.ends v03_dut_dummy


Xv03_ld01_1 v03_ld01_1_y n01 0 vdd 0 v03_dut_dummy
Xv03_ld01_2 v03_ld01_2_y n01 0 vdd 0 v03_dut_dummy
Xv03_ld01_3 v03_ld01_3_y n01 0 vdd 0 v03_dut_dummy
Xv03_ld02_1 v03_ld02_1_y n02 0 vdd 0 v03_dut_dummy
Xv03_ld02_2 v03_ld02_2_y n02 0 vdd 0 v03_dut_dummy
Xv03_ld02_3 v03_ld02_3_y n02 0 vdd 0 v03_dut_dummy
Xv03_ld03_1 v03_ld03_1_y n03 0 vdd 0 v03_dut_dummy
Xv03_ld03_2 v03_ld03_2_y n03 0 vdd 0 v03_dut_dummy
Xv03_ld03_3 v03_ld03_3_y n03 0 vdd 0 v03_dut_dummy
Xv03_ld04_1 v03_ld04_1_y n04 0 vdd 0 v03_dut_dummy
Xv03_ld04_2 v03_ld04_2_y n04 0 vdd 0 v03_dut_dummy
Xv03_ld04_3 v03_ld04_3_y n04 0 vdd 0 v03_dut_dummy
Xv03_ld05_1 v03_ld05_1_y n05 0 vdd 0 v03_dut_dummy
Xv03_ld05_2 v03_ld05_2_y n05 0 vdd 0 v03_dut_dummy
Xv03_ld05_3 v03_ld05_3_y n05 0 vdd 0 v03_dut_dummy
Xv03_ld06_1 v03_ld06_1_y n06 0 vdd 0 v03_dut_dummy
Xv03_ld06_2 v03_ld06_2_y n06 0 vdd 0 v03_dut_dummy
Xv03_ld06_3 v03_ld06_3_y n06 0 vdd 0 v03_dut_dummy
Xv03_ld07_1 v03_ld07_1_y n07 0 vdd 0 v03_dut_dummy
Xv03_ld07_2 v03_ld07_2_y n07 0 vdd 0 v03_dut_dummy
Xv03_ld07_3 v03_ld07_3_y n07 0 vdd 0 v03_dut_dummy
Xv03_ld08_1 v03_ld08_1_y n08 0 vdd 0 v03_dut_dummy
Xv03_ld08_2 v03_ld08_2_y n08 0 vdd 0 v03_dut_dummy
Xv03_ld08_3 v03_ld08_3_y n08 0 vdd 0 v03_dut_dummy
Xv03_ld09_1 v03_ld09_1_y n09 0 vdd 0 v03_dut_dummy
Xv03_ld09_2 v03_ld09_2_y n09 0 vdd 0 v03_dut_dummy
Xv03_ld09_3 v03_ld09_3_y n09 0 vdd 0 v03_dut_dummy
Xv03_ld10_1 v03_ld10_1_y n10 0 vdd 0 v03_dut_dummy
Xv03_ld10_2 v03_ld10_2_y n10 0 vdd 0 v03_dut_dummy
Xv03_ld10_3 v03_ld10_3_y n10 0 vdd 0 v03_dut_dummy
Xv03_ld11_1 v03_ld11_1_y out 0 vdd 0 v03_dut_dummy
Xv03_ld11_2 v03_ld11_2_y out 0 vdd 0 v03_dut_dummy
Xv03_ld11_3 v03_ld11_3_y out 0 vdd 0 v03_dut_dummy
Xv03_ld11_4 v03_ld11_4_y out 0 vdd 0 v03_dut_dummy
* V03 run_id=V03FS_L1S0_0036 family=FS config=L1S0 source_run_id=S1R000099 source_sha256=717959bb374b27e69760fdf36446aea4240d91a878f3ae310f52f73ce15a2c0c acq_sha256=598950c87884f8a29361613318ca9af876dac3b73e1ade3fe3f0a3f8e44629e4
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
.measure tran v03_s11_a WHEN v(out)='VDD/2' FALL=1 TD=1n
.measure tran v03_s11_b WHEN v(out)='VDD/2' RISE=1 TD=9n
.save v(in) v(n01) v(n02) v(n03) v(n04) v(n05) v(n06) v(n07) v(n08) v(n09) v(n10) v(out)
* V03_INSTRUMENTATION_END
.end
