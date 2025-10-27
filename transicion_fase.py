#%% Agua en congelamiento/descongelamiento
'''
Rutina para leer .csv del sensor Rugged y calcular dT/dt 
en la Temperatura de Equilibrio 
'''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
from glob import glob
from datetime import datetime
from uncertainties import ufloat, unumpy
#%% Lector Templog
def lector_templog(path):
    '''
    Busca archivo *templog.csv en directorio especificado.
    muestras = False plotea solo T(dt). 
    muestras = True plotea T(dt) con las muestras superpuestas
    Retorna arrys timestamp,temperatura 
    '''
    data = pd.read_csv(path,sep=';',header=5,
                            names=('Timestamp','T_CH1','T_CH2'),usecols=(0,1,2),
                            decimal=',',engine='python') 
    temp_CH1  = pd.Series(data['T_CH1']).to_numpy(dtype=float)
    temp_CH2  = pd.Series(data['T_CH2']).to_numpy(dtype=float)
    timestamp = np.array([datetime.strptime(date,'%Y/%m/%d %H:%M:%S') for date in data['Timestamp']]) 

    return timestamp,temp_CH1, temp_CH2
#%% Levanto data
path_1='251027_102938_Agua_CPA_1.csv'
path_2='251027_114339_Agua_CPA_2.csv'
path_3='251027_122952_Agua_CPA_3.csv'
path_4='251027_124415_Agua_CPA_4.csv'


t_1,T_agua_1,T_CPA_1=lector_templog(path_1)
t_2,T_agua_2,T_CPA_2=lector_templog(path_2)
t_3,T_agua_3,T_CPA_3=lector_templog(path_3)
t_4,T_agua_4,T_CPA_4=lector_templog(path_4)
#%%

t_1 = np.array([(tt-t_1[0]).total_seconds() for tt in t_1])
t_2 = np.array([(tt-t_2[0]).total_seconds() for tt in t_2])
t_3 = np.array([(tt-t_3[0]).total_seconds() for tt in t_3])
t_4 = np.array([(tt-t_4[0]).total_seconds() for tt in t_4])

#%% Ploteo todo 
fig, (a1,a2,a3,a4)=plt.subplots(4,1,figsize=(10,10),constrained_layout=True,sharex=True)

a1.plot(t_1,T_agua_1,'-',label='Agua')
a1.plot(t_1,T_CPA_1,'-',c='tab:orange',label='CPA')

a2.plot(t_2,T_agua_2,'-',label='Agua')
a2.plot(t_2,T_CPA_2,'-',c='tab:orange',label='CPA')

a3.plot(t_3,T_agua_3,'-',label='Agua')
a3.plot(t_3,T_CPA_3,'-',c='tab:orange',label='CPA')
a4.plot(t_4,T_agua_4,'-',label='Agua')
a4.plot(t_4,T_CPA_4,'-',c='tab:orange',label='CPA')

for a in [a1,a2,a3,a4]:
    a.grid()
    a.set_ylabel('T (°C)')
    a.set_xlim(0,)
    a.legend()
    a.axhline(0,c='k',ls='-',lw=0.8)
a4.set_xlabel('t (s)')
plt.savefig('agua_congelamiento_descongelamiento.png',dpi=300)
plt.show()
# %%
fig, (a1,a2,a3,a4)=plt.subplots(4,1,figsize=(10,10),constrained_layout=True)

a1.plot(t_1,T_agua_1,'-',label='Agua')
a1.plot(t_1,T_CPA_1,'-',c='tab:orange',label='CPA')

a2.plot(t_2,T_agua_2,'-',label='Agua')
a2.plot(t_2,T_CPA_2,'-',c='tab:orange',label='CPA')

a3.plot(t_3,T_agua_3,'-',label='Agua')
a3.plot(t_3,T_CPA_3,'-',c='tab:orange',label='CPA')
a4.plot(t_4,T_agua_4,'-',label='Agua')
a4.plot(t_4,T_CPA_4,'-',c='tab:orange',label='CPA')

for a in [a1,a2,a3,a4]:
    a.grid()
    a.set_ylabel('T (°C)')
    a.set_xlim(0,)
    a.legend()
    a.axhline(0,c='k',ls='-',lw=0.8)
    a.set_xlabel('t (s)')
plt.savefig('agua_congelamiento_descongelamiento_scale.png',dpi=300)
plt.show()