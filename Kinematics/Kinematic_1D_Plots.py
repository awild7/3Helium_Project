from Plotting_tools import *

pdf = matplotlib.backends.backend_pdf.PdfPages("Kinematic_1D_Plots.pdf")

ps = np.linspace(0.0,1.0,50)
ct=0.04
bl=0.75
#Plotting the momentum vs xB plot
#fig1, ax0 = plt.subplots(1, 1)
fig1 = plt.figure()
fig1.set_figwidth(8)
fig1.set_figheight(5)

ax1 = plt.axes([0.11, 0.1, 0.7, 0.85])
plt.subplots_adjust(bottom=0.1)

ax1.set_xlim(0,3)
ax1.set_ylim(0,1.0)
ax1.set_ylabel("Initial Momentum [GeV]",fontsize=15)
ax1.set_xlabel(r"$x_{B}$",fontsize=15)

ax_circ = plt.axes([0.375, 0.0, 0.625, 1.0])
ax_circ.axis('off')
ax_circ.set_xlim(0,1)
ax_circ.set_ylim(0,1)

plot_conf(ax_circ,0.83,0.8,0.5000,0.2500,"red",ct)
ax_circ.arrow(0.75,0.75,-0.15,-0.02,color="red",linewidth=2)
plot_conf_2N(ax_circ,0.83,0.6,"black",ct)
ax_circ.arrow(0.75,0.57,-0.43,0,color="black",linewidth=2)
plot_conf(ax_circ,0.83,0.4,0.3333,0.3333,"green",ct)
ax_circ.arrow(0.75,0.4,-0.62,0,color="green",linewidth=2)
plot_conf(ax_circ,0.83,0.2,0.2500,0.5000,"blue",ct)
ax_circ.arrow(0.75,0.17,-0.73,0.08,color="blue",linewidth=2)

ax1.plot(get_Upper_xB_Array(1.0,ps,0.50,0.50,0.00),ps,color="black",linewidth=3)
ax1.plot(get_Lower_xB_Array(1.0,ps,0.50,0.50,0.00),ps,color="black",linewidth=3)
ax1.plot(get_Upper_xB_Array(1.0,ps,0.50,0.25,0.25),ps,color="red",linewidth=2)
ax1.plot(get_Lower_xB_Array(1.0,ps,0.50,0.25,0.25),ps,color="red",linewidth=2)
ax1.plot(get_Upper_xB_Array(1.0,ps,0.33,0.33,0.33),ps,color="green",linewidth=2)
ax1.plot(get_Lower_xB_Array(1.0,ps,0.33,0.33,0.33),ps,color="green",linewidth=2)
ax1.plot(get_Upper_xB_Array(1.0,ps,0.25,0.50,0.25),ps,color="blue",linewidth=2)
ax1.plot(get_Lower_xB_Array(1.0,ps,0.25,0.50,0.25),ps,color="blue",linewidth=2)

ax1.plot(get_Upper_xB_Array(2.0,ps,0.50,0.50,0.00),ps,color="black",linewidth=bl,linestyle="--")
ax1.plot(get_Lower_xB_Array(2.0,ps,0.50,0.50,0.00),ps,color="black",linewidth=bl,linestyle="--")
ax1.plot(get_Upper_xB_Array(2.0,ps,0.50,0.25,0.25),ps,color="red",linewidth=bl,linestyle="--")
ax1.plot(get_Lower_xB_Array(2.0,ps,0.50,0.25,0.25),ps,color="red",linewidth=bl,linestyle="--")
ax1.plot(get_Upper_xB_Array(2.0,ps,0.33,0.33,0.33),ps,color="green",linewidth=bl,linestyle="--")
ax1.plot(get_Lower_xB_Array(2.0,ps,0.33,0.33,0.33),ps,color="green",linewidth=bl,linestyle="--")
ax1.plot(get_Upper_xB_Array(2.0,ps,0.25,0.50,0.25),ps,color="blue",linewidth=bl,linestyle="--")
ax1.plot(get_Lower_xB_Array(2.0,ps,0.25,0.50,0.25),ps,color="blue",linewidth=bl,linestyle="--")

ax1.plot(get_Upper_xB_Array(3.0,ps,0.50,0.50,0.00),ps,color="black",linewidth=bl,linestyle=":")
ax1.plot(get_Lower_xB_Array(3.0,ps,0.50,0.50,0.00),ps,color="black",linewidth=bl,linestyle=":")
ax1.plot(get_Upper_xB_Array(3.0,ps,0.50,0.25,0.25),ps,color="red",linewidth=bl,linestyle=":")
ax1.plot(get_Lower_xB_Array(3.0,ps,0.50,0.25,0.25),ps,color="red",linewidth=bl,linestyle=":")
ax1.plot(get_Upper_xB_Array(3.0,ps,0.33,0.33,0.33),ps,color="green",linewidth=bl,linestyle=":")
ax1.plot(get_Lower_xB_Array(3.0,ps,0.33,0.33,0.33),ps,color="green",linewidth=bl,linestyle=":")
ax1.plot(get_Upper_xB_Array(3.0,ps,0.25,0.50,0.25),ps,color="blue",linewidth=bl,linestyle=":")
ax1.plot(get_Lower_xB_Array(3.0,ps,0.25,0.50,0.25),ps,color="blue",linewidth=bl,linestyle=":")

pdf.savefig(fig1)         




pdf.close()



 
