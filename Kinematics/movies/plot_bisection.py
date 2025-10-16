import numpy as np
from matplotlib import pyplot as plt
from matplotlib.animation import FuncAnimation
plt.style.use('seaborn-pastel')
import math

i3= 1 / np.sqrt(3)
fig, axs = plt.subplots(1, 2)
fig.set_figwidth(10)
fig.set_figheight(4)
#fig = plt.figure()
#axs[0] = plt.axes(xlim=(-i3-0.05,i3+0.05), ylim=(-0.05,1.05))
axs[0].set_xlim(-i3-0.05,i3+0.05)
axs[0].set_ylim(-0.05,1.05)
axs[0].axis('off')
axs[0].plot([-i3,0,i3,-i3],[0,1,0,0],'k',linewidth=2)
axs[0].plot([-i3/2,0],[1/2,0],'m:',linewidth=1)
point, = axs[0].plot([], [], lw=3, color='red', marker = 'o')

d=0.1

axs[1].axis('off')
axs[1].set_xlim(-1,1)
axs[1].set_ylim(-1,1)
axs[1].text(0.5,0.5,'Lead \n Particle',fontsize=12)
#circle1 = plt.Circle((d, 0), d, color='k',fill=False)
#axs[1].add_patch(circle1)
line1, = axs[1].plot([], [], lw=3, color='black')
line2, = axs[1].plot([], [], lw=3, color='blue')
line3, = axs[1].plot([], [], lw=3, color='blue')

comb=[point,line1]

def init():
    point.set_data([], [])
    line1.set_data([], [])
    line2.set_data([], [])
    line3.set_data([], [])
    return comb

def animate(i):
    x = [-(i3/2) + (i/200.0)*(i3/2)]
    y = [0.5 - (i/200.0)*(0.5)]
    point.set_data(x, y)
    f1 = (1 - y[0]) / 2
    f2 = (np.sqrt(3)*x[0] + y[0] + 1)/4
    f3 = 1 - f1 - f2
    theta12 = math.pi - math.acos((f1*f1 + f2*f2 - f3*f3)/(2*f1*f2))
    line1.set_data([0,f1], [0,0])
    line2.set_data([0,f2*math.cos(theta12)], [0,f2*math.sin(theta12)])
    line3.set_data([0,-f1-f2*math.cos(theta12)], [0,-f2*math.sin(theta12)])
    return comb

anim = FuncAnimation(fig, animate, init_func=init,
                               frames=200, interval=20, blit=True)


anim.save('Recoil_quarter.gif', writer='imagemagick')
