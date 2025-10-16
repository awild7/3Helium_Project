from Plotting_tools import *

pdf = matplotlib.backends.backend_pdf.PdfPages("Wavefunction_Plots_pmiss.pdf")

#Creating Axes
Pot = 'AV8'
Xs = np.linspace(-i3,i3,501)
Ys = np.linspace(0,1,501)
Zs=range(16,50)
V_min=-11
V_max=1
levels = np.linspace(V_min, V_max, 100)
mycolors = ['blue','aqua','black','yellowgreen','red','red','red']
xp = [0.490,0.490,0.490,0.255,0.255,0.020,0.33333]
yp = [0.490,0.255,0.020,0.255,0.490,0.490,0.33333]


for i in Zs:

    fig, ax = plt.subplots(1,2,gridspec_kw={'width_ratios': [1, 1.5]})
    fig.set_figwidth(9)
    fig.set_figheight(4)
    fig.subplots_adjust(left=0.08, bottom=0.13, right=1, top=0.9, wspace=0.15, hspace=0)
    pmiss=i/50.0
    print(pmiss)
    
    wf_array_2D = np.transpose(np.loadtxt('../Wavefunction_Arrays/'+ Pot +'_Arrays/Shape_3N_pp_'+ str(i) +'_pmiss.txt'))
    CS=plt.contourf(Xs,Ys,np.log10(wf_array_2D),levels,cmap=plt.cm.nipy_spectral,vmax=V_max,vmin=V_min)
    cbar=fig.colorbar(CS, ticks=[-11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1])
    cbar.ax.set_yticklabels(['-11', '-10', '-9', '-8', '-7', '-6', '-5', '-4', '-3', '-2', '-1', '0', '1']) 
    add_axes(ax[1])
    ax[1].text(1.3*i3,-0.15,'$log(|\phi^{2}|)$',horizontalalignment='center',verticalalignment='center',fontsize=15)
    ax[1].text(-1.2*i3,1,r'$p_{Miss}=$ '+str(round(pmiss,2))+'GeV',horizontalalignment='left',verticalalignment='center',fontsize=13)


    ax[0].set_ylabel(r'$log(|\phi^{2}|)$')
    ax[0].set_xlabel(r'$p_{Miss} [GeV]$')
    ax[0].set_xlim(0.3,1.0)
    ax[0].set_ylim(V_min,V_max)
    ax[0].text(0.75,-1,Pot,horizontalalignment='center',verticalalignment='center',fontsize=20)
    plot_Color_Line(ax[0],pmiss,levels,plt.cm.nipy_spectral)
    for j in (0,1,2,3,6):
        wf_array_1D = np.loadtxt('../Wavefunction_Arrays/'+ Pot +'_Arrays/OneDim_3N_pp_'+ str(j+1) +'_pmiss.txt')
        ax[0].plot(wf_array_1D[:,0],np.log10(wf_array_1D[:,1]),color=mycolors[j])
        plot_Point(ax[1],xp[j],yp[j],mycolors[j])
    
    pdf.savefig(fig)         

pdf.close()



 
