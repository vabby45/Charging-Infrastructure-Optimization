import pyomo.core
from pyomo.environ import *
from Inputs import *

# Define the model
mod = ConcreteModel()
N = hours_considered*FactorTime
mod.hours = RangeSet(0,N-1,1)
mod.hours2 = RangeSet(0,N-2,1)



# ------------------------- General Variables  ------------------------- #
mod.N_charger = Var(domain=PositiveIntegers)

# ------------------------- Variables for each vehicle ------------------------- #

### Vehicle_1
mod.P_in1     = Var(mod.hours, within =NonNegativeReals)
mod.E_stock1 = Var(mod.hours, within=NonNegativeReals)
mod.C_sig1   = Var(mod.hours, domain=Binary)

### Vehicle_2
mod.P_in2     = Var(mod.hours, within = NonNegativeReals)
mod.E_stock2 = Var(mod.hours, within=NonNegativeReals)
mod.C_sig2   = Var(mod.hours, domain=Binary)

### Vehicle_3
mod.P_in3    = Var(mod.hours, within = NonNegativeReals)
mod.E_stock3 = Var(mod.hours, within=NonNegativeReals)
mod.C_sig3   = Var(mod.hours, domain=Binary)

### Vehicle_4
mod.P_in4   = Var(mod.hours, within = NonNegativeReals)
mod.E_stock4 = Var(mod.hours, within=NonNegativeReals)
mod.C_sig4   = Var(mod.hours, domain=Binary)
### Vehicle_5
mod.P_in5   = Var(mod.hours, within = NonNegativeReals)
mod.E_stock5 = Var(mod.hours, within=NonNegativeReals)
mod.C_sig5   = Var(mod.hours, domain=Binary)
### Vehicle_6
mod.P_in6   = Var(mod.hours, within = NonNegativeReals)
mod.E_stock6 = Var(mod.hours, within=NonNegativeReals)
mod.C_sig6   = Var(mod.hours, domain=Binary)
### Vehicle_7
mod.P_in7   = Var(mod.hours, within = NonNegativeReals)
mod.E_stock7 = Var(mod.hours, within=NonNegativeReals)
mod.C_sig7   = Var(mod.hours, domain=Binary)
### Vehicle_8
mod.P_in8   = Var(mod.hours, within = NonNegativeReals)
mod.E_stock8 = Var(mod.hours, within=NonNegativeReals)
mod.C_sig8   = Var(mod.hours, domain=Binary)

# ------------------------- Constraints ------------------------- #
def initial_stock(stock):
    return stock[0]==stock[N-1]

def charging_EV(mod, j, Pin, T_profile, C_signal):
    return Pin[j]==Pch*T_profile[j]*C_signal[j]
def max_charge(mod,j,stock,stor_in,stor_out):
    return stock[j+1] <= stock[j] + stor_in[j] + stor_out[j]
def max_stock(mod, j, stock, Emax):
    return stock[j] <= Emax
def min_stock(mod, j, stock, Emin):
    return stock[j] >= Emin
def EV_chargerVSchargStation(mod,j):
    return mod.C_sig1[j]+mod.C_sig2[j]+mod.C_sig3[j]+mod.C_sig4[j]+mod.C_sig5[j]+mod.C_sig6[j]+mod.C_sig7[j]+mod.C_sig8[j] <= mod.N_charger

### EACH VEHICLE ####
mod.EV_init_stock1 = Constraint(rule=initial_stock(mod.E_stock1))
mod.E_input1 = Constraint(mod.hours, rule=lambda mod, j:charging_EV(mod, j, Pin=mod.P_in1, T_profile=T_profile1, C_signal=mod.C_sig1))
mod.E_timeStor1 = Constraint(mod.hours2, rule=lambda mod, j:max_charge(mod, j, stock=mod.E_stock1, stor_in=mod.P_in1, stor_out=P_out1))
mod.Stock_max1 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock1, Emax=Emax))
#mod.Stock_min1 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock1, Emax=Emin))

mod.EV_init_stock2 = Constraint(rule=initial_stock(mod.E_stock2))
mod.E_input2 = Constraint(mod.hours, rule=lambda mod, j:charging_EV(mod, j, Pin=mod.P_in2, T_profile=T_profile2, C_signal=mod.C_sig2))
mod.E_timeStor2 = Constraint(mod.hours2, rule=lambda mod, j:max_charge(mod, j, stock=mod.E_stock2, stor_in=mod.P_in2, stor_out=P_out2))
mod.Stock_max2 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock2, Emax=Emax))
#mod.Stock_min2 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock2, Emax=Emin))

mod.EV_init_stock3 = Constraint(rule=initial_stock(mod.E_stock3))
mod.E_input3 = Constraint(mod.hours, rule=lambda mod, j:charging_EV(mod, j, Pin=mod.P_in3, T_profile=T_profile3, C_signal=mod.C_sig3))
mod.E_timeStor3 = Constraint(mod.hours2, rule=lambda mod, j:max_charge(mod, j, stock=mod.E_stock3, stor_in=mod.P_in3, stor_out=P_out3))
mod.Stock_max3 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock3, Emax=Emax))

mod.EV_init_stock4 = Constraint(rule=initial_stock(mod.E_stock4))
mod.E_input4 = Constraint(mod.hours, rule=lambda mod, j:charging_EV(mod, j, Pin=mod.P_in4, T_profile=T_profile4, C_signal=mod.C_sig4))
mod.E_timeStor4 = Constraint(mod.hours2, rule=lambda mod, j:max_charge(mod, j, stock=mod.E_stock4, stor_in=mod.P_in4, stor_out=P_out4))
mod.Stock_max4 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock4, Emax=Emax))

mod.EV_init_stock5 = Constraint(rule=initial_stock(mod.E_stock5))
mod.E_input5 = Constraint(mod.hours, rule=lambda mod, j:charging_EV(mod, j, Pin=mod.P_in5, T_profile=T_profile5, C_signal=mod.C_sig5))
mod.E_timeStor5 = Constraint(mod.hours2, rule=lambda mod, j:max_charge(mod, j, stock=mod.E_stock5, stor_in=mod.P_in5, stor_out=P_out5))
mod.Stock_max5 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock5, Emax=Emax))

mod.EV_init_stock6 = Constraint(rule=initial_stock(mod.E_stock6))
mod.E_input6 = Constraint(mod.hours, rule=lambda mod, j:charging_EV(mod, j, Pin=mod.P_in6, T_profile=T_profile6, C_signal=mod.C_sig6))
mod.E_timeStor6 = Constraint(mod.hours2, rule=lambda mod, j:max_charge(mod, j, stock=mod.E_stock6, stor_in=mod.P_in6, stor_out=P_out6))
mod.Stock_max6 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock6, Emax=Emax))

mod.EV_init_stock7 = Constraint(rule=initial_stock(mod.E_stock7))
mod.E_input7 = Constraint(mod.hours, rule=lambda mod, j:charging_EV(mod, j, Pin=mod.P_in7, T_profile=T_profile7, C_signal=mod.C_sig7))
mod.E_timeStor7 = Constraint(mod.hours2, rule=lambda mod, j:max_charge(mod, j, stock=mod.E_stock7, stor_in=mod.P_in7, stor_out=P_out7))
mod.Stock_max7 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock7, Emax=Emax))

mod.EV_init_stock8 = Constraint(rule=initial_stock(mod.E_stock8))
mod.E_input8 = Constraint(mod.hours, rule=lambda mod, j:charging_EV(mod, j, Pin=mod.P_in8, T_profile=T_profile8, C_signal=mod.C_sig8))
mod.E_timeStor8 = Constraint(mod.hours2, rule=lambda mod, j:max_charge(mod, j, stock=mod.E_stock8, stor_in=mod.P_in8, stor_out=P_out8))
mod.Stock_max8 = Constraint(mod.hours, rule=lambda mod, j:max_stock(mod, j, stock=mod.E_stock8, Emax=Emax))

### GENERAL ####
mod.OccupiedCharging = Constraint(mod.hours, rule=lambda mod, j :EV_chargerVSchargStation(mod,j))

