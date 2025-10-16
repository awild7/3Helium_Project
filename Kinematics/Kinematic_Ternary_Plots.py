from Plotting_tools import *

pdf = matplotlib.backends.backend_pdf.PdfPages("Kinematic_Plots.pdf")

ps = np.linspace(0.0,1.0,50)
ct=0.03

#Plot the ternay xB plot

d=0.0001
ps = np.linspace(0.0,1.0,50)
Xs = np.linspace(-i3+d,i3-d,50)
Ys = np.linspace(d,1-d,50)
xB_array_2=[]
pmiss_array_2=[]
xB_array_5=[]
xB_array_100=[]
for Y in Ys:
    print(Y)
    xB_array_2_row=[]
    pmiss_array_2_row=[]
    xB_array_5_row=[]
    xB_array_100_row=[]
    for X in Xs:
        [f1,f2] = lin_to_tern(X,Y)
        f3 = 1-(f1+f2)
        if((f2>0.5) or (f3<0) or (f3>0.5)):
            xB_array_2_row.append(np.nan)
            pmiss_array_2_row.append(np.nan)
            xB_array_5_row.append(np.nan)
            xB_array_100_row.append(np.nan)
        else:
            xBs_2 = get_Upper_xB_Array(2.0,ps,f1,f2,f3)
            max_2 = max(xBs_2) if max(xBs_2)>1 else 1
            point_pmiss = 0.3 if max_2 == 1 else ps[xBs_2.index(max_2)]
            xBs_5= get_Upper_xB_Array(5.0,ps,f1,f2,f3)
            max_5 = max(xBs_5) if max(xBs_5)>1 else 1
            xBs_100= get_Upper_xB_Array(100.0,ps,f1,f2,f3)
            max_100 = max(xBs_100) if max(xBs_100)>1 else 1
            
            xB_array_2_row.append(max_2)
            pmiss_array_2_row.append(point_pmiss)
            xB_array_5_row.append(max_5)
            xB_array_100_row.append(max_100)
    xB_array_2.append(xB_array_2_row)
    pmiss_array_2.append(pmiss_array_2_row)
    xB_array_5.append(xB_array_5_row)
    xB_array_100.append(xB_array_100_row)

fig2, ax2 = plt.subplots(1, 1)
fig2.set_figwidth(7)
fig2.set_figheight(5)
CS=plt.contourf(Xs,Ys,xB_array_2,13,cmap=plt.cm.jet,vmax=3,vmin=1)
plt.contour(Xs,Ys,xB_array_2,[1,2],colors="white")
cbar=fig2.colorbar(CS)
plt.clim(1.0, 3.0)
add_axes(ax2)
ax2.text(-1*i3,1.0,r'$Q^{2}=2 [GeV]$',horizontalalignment='center',verticalalignment='center',fontsize=20)
ax2.text(1.3*i3,-0.1,'$x_{B}$',horizontalalignment='center',verticalalignment='center',fontsize=15)
pdf.savefig(fig2)         

fig2, ax2 = plt.subplots(1, 1)
fig2.set_figwidth(7)
fig2.set_figheight(5)
CS=plt.contourf(Xs,Ys,pmiss_array_2,13,cmap=plt.cm.jet,vmax=1.0,vmin=0.3)
cbar=fig2.colorbar(CS)
plt.clim(0.3, 1.0)
add_axes(ax2)
ax2.text(-1*i3,1.0,r'$Q^{2}=2 [GeV]$',horizontalalignment='center',verticalalignment='center',fontsize=20)
ax2.text(1.3*i3,-0.1,'$p_{Miss}$',horizontalalignment='center',verticalalignment='center',fontsize=15)
pdf.savefig(fig2)         

fig3, ax3 = plt.subplots(1, 1)
fig3.set_figwidth(7)
fig3.set_figheight(5)
CS=plt.contourf(Xs,Ys,xB_array_5,13,cmap=plt.cm.jet,vmax=3,vmin=1)
plt.contour(Xs,Ys,xB_array_5,[1,2],colors="white")
cbar=fig3.colorbar(CS)
plt.clim(1.0, 3.0)
add_axes(ax3)
ax3.text(-1*i3,1.0,r'$Q^{2}=5 [GeV]$',horizontalalignment='center',verticalalignment='center',fontsize=20)
ax3.text(1.3*i3,-0.1,'$x_{B}$',horizontalalignment='center',verticalalignment='center',fontsize=15)
pdf.savefig(fig3)         

fig4, ax4 = plt.subplots(1, 1)
fig4.set_figwidth(7)
fig4.set_figheight(5)
CS=plt.contourf(Xs,Ys,xB_array_100,13,cmap=plt.cm.jet,vmax=3,vmin=1)
plt.contour(Xs,Ys,xB_array_100,[1,2],colors="white")
cbar=fig4.colorbar(CS)
plt.clim(1.0, 3.0)
add_axes(ax4)
ax4.text(-1*i3,1.0,r'$Q^{2}=100 [GeV]$',horizontalalignment='center',verticalalignment='center',fontsize=20)
ax4.text(1.3*i3,-0.1,'$x_{B}$',horizontalalignment='center',verticalalignment='center',fontsize=15)
pdf.savefig(fig4)         

fig4, ax4 = plt.subplots(1, 1)
fig4.set_figwidth(5.6)
fig4.set_figheight(5)
add_axes_NoNameLabel(ax4)

ns=1/12.0
plot_conf_on_tern(ax4,3/8 + ns,3/8 + ns)
plot_conf_on_tern(ax4,3/8 + ns,2/8 + ns)
plot_conf_on_tern(ax4,3/8 + ns,1/8 + ns)
plot_conf_on_tern(ax4,3/8 + ns,0/8 + ns)
plot_conf_on_tern(ax4,2/8 + ns,3/8 + ns)
plot_conf_on_tern(ax4,2/8 + ns,2/8 + ns)
plot_conf_on_tern(ax4,2/8 + ns,1/8 + ns)
plot_conf_on_tern(ax4,1/8 + ns,3/8 + ns)
plot_conf_on_tern(ax4,1/8 + ns,2/8 + ns)
plot_conf_on_tern(ax4,0/8 + ns,3/8 + ns)

plot_conf_on_tern(ax4,4/8 - ns,4/8 - ns)
plot_conf_on_tern(ax4,4/8 - ns,3/8 - ns)
plot_conf_on_tern(ax4,4/8 - ns,2/8 - ns)
plot_conf_on_tern(ax4,3/8 - ns,4/8 - ns)
plot_conf_on_tern(ax4,3/8 - ns,3/8 - ns)
plot_conf_on_tern(ax4,2/8 - ns,4/8 - ns)

pdf.savefig(fig4)         


pdf.close()



 
