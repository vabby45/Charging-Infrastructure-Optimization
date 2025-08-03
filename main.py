import os
from io import StringIO
from OptimizationProblem import *
from datetime import datetime
import matplotlib.pyplot as plt

FactorCapex = 24/hours_considered
CAPEX_charger =  328.7671233/FactorCapex # SEK/day
costGrid = sum((mod.P_in1[slot]+mod.P_in2[slot]+mod.P_in3[slot]+mod.P_in4[slot]+mod.P_in5[slot]+mod.P_in6[slot]+mod.P_in7[slot]+mod.P_in8[slot]) * C_elec[slot] for slot in range(N))
cost_system = costGrid + mod.N_charger * CAPEX_charger


mod.obj = Objective(expr=cost_system, sense=minimize)
solver_exe = 'C:\Program Files\glpk-4.65\w64\glpsol'
solver = SolverFactory('glpk',executable=solver_exe)
start_time = datetime.now()
results = solver.solve(mod,tee=True,logfile='solver.log')
mod.display()
results.write()
# Specify the directory path
directory_path = "Results"
# Create the directory if it doesn't already exist
os.makedirs(directory_path, exist_ok=True)
output = StringIO()
mod.pprint(ostream=output)
# check the solver status and termination condition
results.write(filename="Results/solution.sol")#, format='sol')
with open('Results/solution.txt', 'w') as f:
    # Write the content of model.pprint() to the file
    #f.write(output.getvalue())
    f.write("Number of Chargers: "+ str(mod.N_charger())+"\n")
    f.write("Cost of system: "+ str(cost_system())+"\n")
    f.write("C_sig 1 : "+ str(mod.C_sig1[:]())+"\n")
    f.write("C_sig 2 : "+ str(mod.C_sig2[:]())+"\n")
    f.write("C_sig 3 : "+ str(mod.C_sig3[:]())+"\n")
    f.write("C_sig 4 : "+ str(mod.C_sig4[:]())+"\n")
    f.write("C_sig 5 : "+ str(mod.C_sig5[:]())+"\n")
    f.write("C_sig 6 : "+ str(mod.C_sig6[:]())+"\n")
    f.write("C_sig 7 : "+ str(mod.C_sig7[:]())+"\n")
    f.write("C_sig 8 : "+ str(mod.C_sig8[:]())+"\n")

    f.write("Battery Energy 1 : " +str(mod.E_stock1[:]())+"\n")
    f.write("Battery Energy 2 : " +str(mod.E_stock2[:]())+"\n")
    f.write("Battery Energy 3 : " +str(mod.E_stock3[:]())+"\n")
    f.write("Battery Energy 4 : " +str(mod.E_stock4[:]())+"\n")
    f.write("Battery Energy 5 : " +str(mod.E_stock5[:]())+"\n")
    f.write("Battery Energy 6 : " +str(mod.E_stock6[:]())+"\n")
    f.write("Battery Energy 7 : " +str(mod.E_stock7[:]())+"\n")
    f.write("Battery Energy 8 : " +str(mod.E_stock8[:]())+"\n")

f.close()

"""f.close()
print("Number of Chargers: ", mod.N_charger())
print("Cost of system: ",cost_system())
print("C_sig 1 :", mod.C_sig1[:]())
print("C_sig 2 :", mod.C_sig2[:]())
print("C_sig 3 :", mod.C_sig3[:]())
print("C_sig 4 :", mod.C_sig4[:]())
print("C_sig 5 :", mod.C_sig5[:]())
print("C_sig 6 :", mod.C_sig6[:]())
print("C_sig 7 :", mod.C_sig7[:]())
print("C_sig 8 :", mod.C_sig8[:]())

print("Battery Energy 1 :", mod.E_stock1[:]())
print("Battery Energy 2 :", mod.E_stock2[:]())
print("Battery Energy 3 :", mod.E_stock3[:]())
print("Battery Energy 4 :", mod.E_stock4[:]())
print("Battery Energy 5 :", mod.E_stock5[:]())
print("Battery Energy 6 :", mod.E_stock6[:]())
print("Battery Energy 7 :", mod.E_stock7[:]())
print("Battery Energy 8 :", mod.E_stock8[:]())"""

fig, ax = plt.subplots(figsize=(11,4))
#ax.plot(mod.H_out_tech1[:]()-mod.H_in_tech1[:]())
#ax.scatter(mod.hours, mod.E_stock1[:](),label="Charged Vehicle 1")
#ax.scatter(mod.hours, mod.E_stock2[:](),label="Charged Vehicle 2")
ax.scatter(mod.hours, mod.C_sig1[:](),label="Charged Vehicle 1")
ax.scatter(mod.hours, mod.C_sig2[:](),label="Charged Vehicle 2")
ax.scatter(mod.hours, mod.C_sig3[:](),label="Charged Vehicle 3")
ax.scatter(mod.hours, mod.C_sig4[:](),label="Charged Vehicle 4")
ax.scatter(mod.hours, mod.C_sig5[:](),label="Charged Vehicle 5")
ax.scatter(mod.hours, mod.C_sig6[:](),label="Charged Vehicle 6")
ax.scatter(mod.hours, mod.C_sig7[:](),label="Charged Vehicle 7")
ax.scatter(mod.hours, mod.C_sig8[:](),label="Charged Vehicle 8")
ax.legend()
ax.set_ylabel("Charged: 1 = YES, 0 = NO")
ax.set_xlabel("Time [h]")
fig.savefig('Results/Output_tot.png')
plt.show()



