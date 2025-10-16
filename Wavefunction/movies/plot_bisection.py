import numpy as np
from matplotlib import pyplot as plt
from matplotlib.animation import FuncAnimation
plt.style.use('seaborn-pastel')
import math


i3= 1 / np.sqrt(3)
Xs = np.linspace(-i3,i3,501)
Ys = np.linspace(0,1,501)
levels = np.linspace(-11, 1, 100)
Pots = ['AV8']
Zs=[4,5,6,7,8,9,10,11,12,13,14,15]

fig, axs = plt.subplots(1, 2)
fig.set_figwidth(10)
fig.set_figheight(4)
axs[0].plot([-i3,0,i3,-i3],[0,1,0,0],'k',linewidth=2)
axs[0].plot([-i3/2,0],[1/2,0],'m:',linewidth=1)
point, = axs[0].plot([], [], lw=3, color='red', marker = 'o')

def plotme(ax,array1d):
    CS = ax.contourf(Xs,Ys,np.log10(np.array(array1d).reshape(501,501)),levels,cmap=plt.cm.nipy_spectral,vmax=1,vmin=-11)
    cbar=fig.colorbar(CS, ticks=[-11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1])
    cbar.ax.set_yticklabels(['-11', '-10', '-9', '-8', '-7', '-6', '-5', '-4', '-3', '-2', '-1', '0', '1']) 
    add_axes(ax)
    ax.text(-1*i3,1.00,Pot,horizontalalignment='center',verticalalignment='center',fontsize=20)
    ax.text(-1*i3,0.9,r'$p_{tot}=$ '+str(round(i*0.2,2))+'GeV',horizontalalignment='center',verticalalignment='center',fontsize=15)
    ax.text(1.3*i3,-0.15,'$log(|\phi^{2}|)$',horizontalalignment='center',verticalalignment='center',fontsize=15)
    return CS
    
d=0.1

CS = plotme(axs[1],[])

comb=[point,CS]

def init():
    point.set_data([], [])
    CS.set_data([])
    return comb

def animate(i):
    x = [0]
    y = [0.5 - (i/200.0)*(0.5)]
    point.set_data(x, y)
    wf_array = np.transpose(np.loadtxt('Wavefunction_Arrays/'+ Pot +'_Arrays/Shape_3N_pp_'+ str(i+4) +'_ptot.txt'))
    CS.set_data(wf_array.flatten())
    return comb

anim = FuncAnimation(fig, animate, init_func=init,
                               frames=30, interval=20, blit=True)


anim.save('Recoil_quarter.gif', writer='imagemagick')
