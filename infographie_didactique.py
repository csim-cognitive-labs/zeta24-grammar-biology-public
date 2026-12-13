import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np

# --- Figure 1 : l'approche en 4 temps ---
fig, ax = plt.subplots(figsize=(14,8))
ax.set_xlim(0,14); ax.set_ylim(0,8); ax.axis("off")
fig.suptitle("Notre approche : ne pas classer l'objet, étudier sa dynamique", fontsize=17, weight="bold")
steps=[
 ("1. Les objets\nsont connus","Résidus, domaines,\nprotéine : on ne les\nclasse pas.","#7fb3d5"),
 ("2. Les mouvements\nbougent","Transitions entre\nrégimes le long de\nla séquence : S, H, B.","#f0b429"),
 ("3. La jonction\ndécide","Au point de rencontre\nde deux régimes,\nl'interaction naît.","#2a7f62"),
 ("4. Les interactions\nse déploient","Naissance, persistance,\nrupture : la trajectoire\nentière en découle.","#c0392b"),
]
for i,(title,body,color) in enumerate(steps):
    x=0.4+i*3.45
    box=FancyBboxPatch((x,3.2),3.0,3.6,boxstyle="round,pad=0.15",facecolor=color,alpha=0.18,edgecolor=color,lw=2)
    ax.add_patch(box)
    ax.text(x+1.5,6.15,title,ha="center",va="center",fontsize=13,weight="bold",color=color)
    ax.text(x+1.5,4.55,body,ha="center",va="center",fontsize=11)
    if i<3:
        ax.annotate("",xy=(x+3.35,5.0),xytext=(x+3.05,5.0),
                    arrowprops=dict(arrowstyle="->",lw=2.5,color="#333333"))
# sequence strip
seq="SSSS HHHH SSS B HHH SSSS".replace(" ","")
colors={"S":"#7fb3d5","H":"#2a7f62","B":"#c0392b"}
for i,ch in enumerate(seq):
    ax.add_patch(Circle((1.2+i*0.62,2.0),0.27,color=colors[ch]))
    ax.text(1.2+i*0.62,2.0,ch,ha="center",va="center",color="white",weight="bold",fontsize=9)
ax.annotate("jonction\nnaissance",xy=(1.2+4*0.62,2.35),xytext=(3.2,0.55),
            arrowprops=dict(arrowstyle="->",color="#2a7f62",lw=2),ha="center",fontsize=11,color="#2a7f62",weight="bold")
ax.annotate("jonction\nrupture",xy=(1.2+8*0.62,2.35),xytext=(7.6,0.55),
            arrowprops=dict(arrowstyle="->",color="#c0392b",lw=2),ha="center",fontsize=11,color="#c0392b",weight="bold")
ax.text(11.8,1.55,"S = surface\nH = régime d'interaction\nB = rupture",fontsize=11,va="center",
        bbox=dict(boxstyle="round,pad=0.4",facecolor="#f4f4f4",edgecolor="#999999"))
plt.tight_layout(rect=[0,0,1,0.93])
plt.savefig("/home/hatch/workspace/grammar-biology-pilot/docs/infographie_approche.png",dpi=200)
plt.close()

# --- Figure 2 : la trajectoire racontée ---
fig, axes = plt.subplots(1,3,figsize=(15,5.5),gridspec_kw={"width_ratios":[1.4,1,1]})
fig.suptitle("La trajectoire d'une interaction : naissance, persistance, rupture",fontsize=15,weight="bold")
ax=axes[0]
x=np.arange(0,13); deg=np.array([1.6,1.8,2.0,2.3,3.0,3.8,4.4,4.6,4.3,3.4,2.5,2.0,1.8])
ax.plot(x,deg,marker="o",color="#2a7f62",lw=2.5)
ax.axvspan(3.5,8.5,color="#2a7f62",alpha=0.12)
ax.annotate("naissance\n+0,71",xy=(4,3.0),xytext=(0.5,4.7),arrowprops=dict(arrowstyle="->",color="#2a7f62"),fontsize=11,weight="bold",color="#2a7f62")
ax.annotate("rupture\n−0,72",xy=(9,3.4),xytext=(9.5,4.7),arrowprops=dict(arrowstyle="->",color="#c0392b"),fontsize=11,weight="bold",color="#c0392b")
ax.text(6,1.35,"persistance en H\noptimum ≈ 4",ha="center",fontsize=11)
ax.set_xlabel("Position le long de la séquence →"); ax.set_ylabel("Degré d'interaction")
ax.set_title("S → H → S : symétrie presque parfaite"); ax.grid(alpha=0.3)
ax=axes[1]
ax.bar(["Entrée\nS→H","Sortie\nH→S"],[0.106,-0.217],color=["#2a7f62","#c0392b"])
ax.axhline(0,color="black",lw=0.8); ax.set_title("Le mouvement décide\nΔ degré à la jonction"); ax.grid(axis="y",alpha=0.3)
ax=axes[2]
labels=["Observé","Contrôles\n(permutation,\nruns, markovien)"]
ax.bar(labels,[0.323,0.0],yerr=[0.032,0.03],capsize=5,color=["#2a7f62","#999999"])
ax.set_title("Validation v5\nl'effet survit aux contrôles"); ax.set_ylabel("Métrique de jonction"); ax.grid(axis="y",alpha=0.3)
plt.tight_layout(rect=[0,0,1,0.88])
plt.savefig("/home/hatch/workspace/grammar-biology-pilot/docs/infographie_trajectoire.png",dpi=200)
print("saved both")
