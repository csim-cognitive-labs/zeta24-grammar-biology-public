import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, axes = plt.subplots(2,2, figsize=(12,8))
fig.suptitle("Ce qui se décide à la jonction\nDynamique des transitions et interactions protéiques", fontsize=15, weight="bold")
ax=axes[0,0]
ax.bar(["Naissance\nS→H","Rupture\nH→S"],[0.71,-0.72],color=["#2a7f62","#c0392b"])
ax.axhline(0,color="black",lw=0.8); ax.set_title("Trajectoire S→H→S : symétrie naissance/rupture")
ax.set_ylabel("Δ degré d'interaction")
ax=axes[0,1]
ax.plot([1,2,3,4,5],[2.81,2.99,3.53,3.89,3.53],marker="o",color="#2a7f62")
ax.set_title("Persistance en H : optimum autour de 4"); ax.set_xlabel("Longueur du séjour"); ax.set_ylabel("Degré moyen")
ax=axes[1,0]
labels=["Observé","Permutation","Shuffle runs","Markovien"]
vals=[0.323,0.0,0.0,0.001]; errs=[0.032,0.021,0.039,0.021]
ax.bar(labels,vals,yerr=errs,capsize=4,color=["#2a7f62","#999999","#999999","#999999"])
ax.set_title("Validation : métrique de jonction vs contrôles"); ax.set_ylabel("Δ S→H − Δ H→S")
ax=axes[1,1]
ax.bar(["Composition","Dynamique","Combiné"],[0.674,0.638,0.688],color=["#7fb3d5","#f0b429","#2a7f62"])
ax.set_ylim(0.5,0.75); ax.set_title("Prédire l'interaction (AUC)"); ax.set_ylabel("AUC")
for ax in axes.flat: ax.grid(axis="y",alpha=0.3)
plt.tight_layout(rect=[0,0,1,0.92])
plt.savefig("docs/infographie_jonction.png",dpi=200)
print("saved")
