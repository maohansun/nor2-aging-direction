* SIM1 canonical NOR2 run_id=S1R000272 corner_id=S1C0091 node=PTM65 VDD=0.85 T=85 N=15 state=n_only model_sha256=1b13b3121bc060ed5970fbbab4fa096b9030bc5ba8647c27dd3551455184deac
.option numdgt=15
.temp 85
.param VDD=0.850000
.param L=65n
.param WN=130n
.param WP=520n
.include "/home/eda/EQCC_ROUTE_A_FINAL_26-34/07_raw_measure/g1/aged_PTM65_n_T85_t10_i02.lib"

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

.subckt nor2_Xg12 y a b vdd vss
MXg12Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg12Mp2 y b netp vdd pmos W='WP' L='L'
MXg12Mn1 y a vss vss nmos W='WN' L='L'
MXg12Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg12

.subckt nor2_Xg13 y a b vdd vss
MXg13Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg13Mp2 y b netp vdd pmos W='WP' L='L'
MXg13Mn1 y a vss vss nmos W='WN' L='L'
MXg13Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg13

.subckt nor2_Xg14 y a b vdd vss
MXg14Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg14Mp2 y b netp vdd pmos W='WP' L='L'
MXg14Mn1 y a vss vss nmos W='WN' L='L'
MXg14Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg14

.subckt nor2_Xg15 y a b vdd vss
MXg15Mp1 netp a vdd vdd pmos W='WP' L='L'
MXg15Mp2 y b netp vdd pmos W='WP' L='L'
MXg15Mn1 y a vss vss nmos W='WN' L='L'
MXg15Mn2 y b vss vss nmos W='WN' L='L'
.ends nor2_Xg15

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
Xg11 n11 n10 0 vdd 0 nor2_Xg11
Xg12 n12 n11 0 vdd 0 nor2_Xg12
Xg13 n13 n12 0 vdd 0 nor2_Xg13
Xg14 n14 n13 0 vdd 0 nor2_Xg14
Xg15 out n14 0 vdd 0 nor2_Xg15
.tran 0.1p 17n 0 0.1p
.measure tran tphl TRIG v(in) VAL=0.425000 RISE=1 TARG v(out) VAL=0.425000 FALL=1
.measure tran tplh TRIG v(in) VAL=0.425000 FALL=1 TARG v(out) VAL=0.425000 RISE=1
.measure tran vin_min MIN v(in) FROM=0.5n TO=5.0n
.measure tran vin_max MAX v(in) FROM=0.5n TO=5.0n
.measure tran vout_min MIN v(out) FROM=0.5n TO=5.0n
.measure tran vout_max MAX v(out) FROM=0.5n TO=5.0n
.include "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/models/PTM65_FRESH_SHAPER.lib"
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
* V03 run_id=V03FS_L0S1_0062 family=FS config=L0S1 source_run_id=S1R000272 source_sha256=a375515cda4f0948d3594a1a58ca81268a15a74a26e6ff165945f781488f182f acq_sha256=598950c87884f8a29361613318ca9af876dac3b73e1ade3fe3f0a3f8e44629e4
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
