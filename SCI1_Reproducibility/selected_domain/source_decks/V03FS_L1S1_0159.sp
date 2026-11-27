* SIM1 canonical NOR2 run_id=S1R000789 corner_id=S1C0263 node=PTM45 VDD=0.85 T=85 N=9 state=p_only model_sha256=01570355c9902b3ccde005cb3113242cbf0ec3e54dff3996cad05fe6d11c9839
.option numdgt=15
.temp 85
.param VDD=0.850000
.param L=45n
.param WN=90n
.param WP=360n
.include "/home/eda/EQCC_ROUTE_A_FINAL_26-34/07_raw_measure/g1/aged_PTM45_p_T85_t10_i02.lib"

Vdd vdd 0 VDD
Vin v03_src 0 PULSE(0 VDD 1n 1p 1p 8n 18n)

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

Xg01 n01 in 0 vdd 0 nor2_Xg01
Xg02 n02 n01 0 vdd 0 nor2_Xg02
Xg03 n03 n02 0 vdd 0 nor2_Xg03
Xg04 n04 n03 0 vdd 0 nor2_Xg04
Xg05 n05 n04 0 vdd 0 nor2_Xg05
Xg06 n06 n05 0 vdd 0 nor2_Xg06
Xg07 n07 n06 0 vdd 0 nor2_Xg07
Xg08 n08 n07 0 vdd 0 nor2_Xg08
Xg09 out n08 0 vdd 0 nor2_Xg09
.tran 0.1p 17n 0 0.1p
.measure tran tphl TRIG v(in) VAL=0.425000 RISE=1 TARG v(out) VAL=0.425000 FALL=1
.measure tran tplh TRIG v(in) VAL=0.425000 FALL=1 TARG v(out) VAL=0.425000 RISE=1
.measure tran vin_min MIN v(in) FROM=0.5n TO=5.0n
.measure tran vin_max MAX v(in) FROM=0.5n TO=5.0n
.measure tran vout_min MIN v(out) FROM=0.5n TO=5.0n
.measure tran vout_max MAX v(out) FROM=0.5n TO=5.0n
.include "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/models/PTM45_FRESH_SHAPER.lib"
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
Xv03_ld09_1 v03_ld09_1_y out 0 vdd 0 v03_dut_dummy
Xv03_ld09_2 v03_ld09_2_y out 0 vdd 0 v03_dut_dummy
Xv03_ld09_3 v03_ld09_3_y out 0 vdd 0 v03_dut_dummy
Xv03_ld09_4 v03_ld09_4_y out 0 vdd 0 v03_dut_dummy
.subckt v03_fresh_shaper y a b vdd vss
Mp1 netp a vdd vdd pmos_fresh W='WP' L='L'
Mp2 y b netp vdd pmos_fresh W='WP' L='L'
Mn1 y a vss vss nmos_fresh W='WN' L='L'
Mn2 y b vss vss nmos_fresh W='WN' L='L'
.ends v03_fresh_shaper


Xv03_sh1 v03_sh1_y v03_src 0 vdd 0 v03_fresh_shaper
Xv03_sh2 in v03_sh1_y 0 vdd 0 v03_fresh_shaper
Xv03_shld1_1 v03_shld1_1_y v03_sh1_y 0 vdd 0 v03_fresh_shaper
Xv03_shld1_2 v03_shld1_2_y v03_sh1_y 0 vdd 0 v03_fresh_shaper
Xv03_shld1_3 v03_shld1_3_y v03_sh1_y 0 vdd 0 v03_fresh_shaper
Xv03_shld2_1 v03_shld2_1_y in 0 vdd 0 v03_fresh_shaper
Xv03_shld2_2 v03_shld2_2_y in 0 vdd 0 v03_fresh_shaper
Xv03_shld2_3 v03_shld2_3_y in 0 vdd 0 v03_fresh_shaper
* V03 run_id=V03FS_L1S1_0159 family=FS config=L1S1 source_run_id=S1R000789 source_sha256=a4582bee17e91ed4d1739bfe30fea4841814542cbf9e8f1ab1789acc9182ace6 acq_sha256=598950c87884f8a29361613318ca9af876dac3b73e1ade3fe3f0a3f8e44629e4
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
.measure tran v03_s09_a WHEN v(out)='VDD/2' FALL=1 TD=1n
.measure tran v03_s09_b WHEN v(out)='VDD/2' RISE=1 TD=9n
.save v(in) v(n01) v(n02) v(n03) v(n04) v(n05) v(n06) v(n07) v(n08) v(out)
* V03_INSTRUMENTATION_END
.end
