* SIM1 canonical NOR2 run_id=S1R000005 corner_id=S1C0002 node=PTM65 VDD=0.75 T=25 N=5 state=n_only model_sha256=8c8638fe0c16e3ff83a120012f09396b4bb3ebdc1d5b02f8f157e0f7e3cb2100
.option numdgt=15
.temp 25
.param VDD=0.750000
.param L=65n
.param WN=130n
.param WP=520n
.include "/home/eda/EQCC_ROUTE_A_FINAL_26-34/07_raw_measure/g1/aged_PTM65_n_T25_t10_i02.lib"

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

Xg01 n01 in 0 vdd 0 nor2_Xg01
Xg02 n02 n01 0 vdd 0 nor2_Xg02
Xg03 n03 n02 0 vdd 0 nor2_Xg03
Xg04 n04 n03 0 vdd 0 nor2_Xg04
Xg05 out n04 0 vdd 0 nor2_Xg05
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
Xv03_ld05_1 v03_ld05_1_y out 0 vdd 0 v03_dut_dummy
Xv03_ld05_2 v03_ld05_2_y out 0 vdd 0 v03_dut_dummy
Xv03_ld05_3 v03_ld05_3_y out 0 vdd 0 v03_dut_dummy
Xv03_ld05_4 v03_ld05_4_y out 0 vdd 0 v03_dut_dummy
* V03 run_id=V03FS_L1S0_0005 family=FS config=L1S0 source_run_id=S1R000005 source_sha256=85ba1bc507bfec7b7f877c7cbdebe011f49958cfe6200385f1688b38ac118709 acq_sha256=598950c87884f8a29361613318ca9af876dac3b73e1ade3fe3f0a3f8e44629e4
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
