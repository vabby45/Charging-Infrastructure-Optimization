import numpy as np
N_vehicle = 2
C_cs = 10000
hours_considered = 4
timeStep = 20 #inMinute
FactorTime = 60//timeStep
print(FactorTime)
elecPrice = np.array([310.29,416.17,477.21,570.43,655.76,1515.82,2779.8,3035.69,3477.09,3844.05,3439.09,3187.67,3038.08,3052.09,3059.05,3118.32,3342.03,3967.07,3425.7,3425.29,3684.19,3112.51,2829.84,2549.66])*1e-3 #SEK/kWh
Pch = 320/FactorTime #kWh
Emax = 60-18 #kWh
Emin = 18 #kWh
Pdis = 15.6/FactorTime #kWh


def profile_func(HourArray):
    a_00 = np.full(FactorTime, HourArray[0])
    a_01 = np.full(FactorTime, HourArray[1])
    a_02 = np.full(FactorTime, HourArray[2])
    a_03 = np.full(FactorTime, HourArray[3])
    #a_04 = np.full(FactorTime, HourArray[4])
    #a_05 = np.full(FactorTime, HourArray[5])
    #a_06 = np.full(FactorTime, HourArray[6])
    #a_07 = np.full(FactorTime, HourArray[7])
    #a_08 = np.full(FactorTime, HourArray[8])
    #a_09 = np.full(FactorTime, HourArray[9])
    #a_10 = np.full(FactorTime, HourArray[10])
    #a_11 = np.full(FactorTime, HourArray[11])
    #a_12 = np.full(FactorTime, HourArray[12])
    #a_13 = np.full(FactorTime, HourArray[13])
    #a_14 = np.full(FactorTime, HourArray[14])
    #a_15 = np.full(FactorTime, HourArray[15])
    #a_16 = np.full(FactorTime, HourArray[16])
    #a_17 = np.full(FactorTime, HourArray[17])
    #a_18 = np.full(FactorTime, HourArray[18])
    #a_19 = np.full(FactorTime, HourArray[19])
    #a_20 = np.full(FactorTime, HourArray[20])
    #a_21 = np.full(FactorTime, HourArray[21])
    #a_22 = np.full(FactorTime, HourArray[22])
    #a_23 = np.full(FactorTime, HourArray[23])
    return np.concatenate([a_00, a_01, a_02, a_03])#, a_04, a_05, a_06, a_07, a_08, a_09, a_10, a_11]) # a_12, a_13, a_14, a_15, a_16, a_17,
         #a_18, a_19, a_20, a_21, a_22, a_23])

C_elec = profile_func(elecPrice[:hours_considered])#np.concatenate([a_00,a_01,a_02,a_03,a_04,a_05,a_06,a_07,a_08,a_09,a_10,a_11,a_12,a_13,a_14,a_15,a_16,a_17,a_18,a_19,a_20,a_21,a_22,a_23])

T_profile1 = [0,1,0,1,0,0,1,0,0,1,0,1,0,1,0,1,0,0,1,0,0,1,0,1]
T_profile2 = [0,1,0,0,1,0,0,1,0,0,1,0,0,1,0,0,1,0,1,0,0,1,0,1]
T_profile3 = [0,1,0,0,1,0,0,1,0,0,1,0,0,1,0,0,1,0,0,1,0,1,0,1]
T_profile4 = [0,0,1,0,0,1,1,0,0,1,0,1,0,0,1,0,0,1,0,1,0,0,1,0]
T_profile5 = [0,0,1,0,1,0,0,1,0,0,1,0,0,0,1,0,1,0,0,1,0,0,1,0]
T_profile6 = [1,0,1,0,0,1,0,0,1,0,0,0,1,0,1,0,0,1,0,0,1,0,1,0]
T_profile7 = [1,0,0,1,0,0,1,0,1,0,0,1,1,0,0,1,0,0,1,0,1,0,0,0]
T_profile8 = [1,0,0,1,0,1,0,0,1,0,0,0,1,0,0,1,0,1,0,0,1,0,0,0]
#np.array([1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0])
#T_profile2 = np.array([1,1,1,1,1,0,0,1,1,0,0,1,1,1,1,1,1,1,1,0,0,1,1,0])

T_profile1 = profile_func(T_profile1[:hours_considered])#np.concatenate([T_profile_morning, T_profile_break, T_profile_morning, T_profile_break, T_profile_morning, T_profile_break])
T_profile2 = profile_func(T_profile2[:hours_considered])#profile_func(T_profile2[:hours_considered])
T_profile3 = profile_func(T_profile3[:hours_considered])#profile_func(T_profile3[:hours_considered])
T_profile4 = profile_func(T_profile4[:hours_considered])
T_profile5 = profile_func(T_profile5[:hours_considered])
T_profile6 = profile_func(T_profile6[:hours_considered])
T_profile7 = profile_func(T_profile7[:hours_considered])
T_profile8 = profile_func(T_profile8[:hours_considered])
P_out1 = Pdis*(T_profile1-1)
P_out2 = Pdis*(T_profile2-1)
P_out3 = Pdis*(T_profile3-1)
P_out4 = Pdis*(T_profile4-1)
P_out5 = Pdis*(T_profile5-1)
P_out6 = Pdis*(T_profile6-1)
P_out7 = Pdis*(T_profile7-1)
P_out8 = Pdis*(T_profile8-1)