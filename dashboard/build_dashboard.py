"""Dashboard 10. Datos FICTICIOS (proyecto industrial inventado). Ejecutar desde la raíz del repo."""
import json, sys, pandas as pd, numpy as np; sys.path.insert(0,"dashboard"); from style import *
k=json.load(open("analysis/kpis.json")); T=pd.read_csv("analysis/simulacion.csv").duracion; sens=pd.read_csv("analysis/sensibilidad.csv").sort_values("corr")
fig,bg=new()
header(bg,"10 · Schedule Risk Analytics",f"El plazo comprometido de {k['plan']:.0f} días se cumple en solo {k['prob_cumplir']*100:.0f}% de los escenarios",
 "Proyecto de montaje industrial (ficticio) · 8 paquetes, 10.000 simulaciones Monte Carlo · datos sintéticos, ver README")
kpis(bg,[("Plazo planificado",f"{k['plan']:.0f} d","suma de valores más probables",BLUE),("Probabilidad de cumplirlo",f"{k['prob_cumplir']*100:.0f}%","con la incertidumbre estimada",RED),
 ("Plazo P50 (mediana)",f"{k['p50']:.0f} d",f"+{k['p50']-k['plan']:.0f} d sobre el plan",AMB),("Plazo P80 (recomendado)",f"{k['p80']:.0f} d",f"+{k['extra_pct']*100:.0f}% sobre el plan",AMB)])
ax=panel(fig,bg,60,370,1000,530,"Distribución del plazo total del proyecto (días)","10.000 escenarios; la línea azul es el compromiso actual",pad=(40,86,40,64))
ax.hist(T,bins=60,color="#2B5C8A",edgecolor=BG,lw=.4); 
for v,c,l in [(k["plan"],BLUE,"Plan"),(k["p50"],AMB,"P50"),(k["p80"],RED,"P80")]:
    ax.axvline(v,color=c,lw=2.6); ax.text(v+.8 if l!="Plan" else v-.8,ax.get_ylim()[1]*.93,f"{l} {v:.0f}",color=c,fontsize=13,fontweight="bold",ha="left" if l!="Plan" else "right")
ax.set_yticks([]); ax.set_xlabel("Días totales",color=MUT,fontsize=12); ax.tick_params(labelsize=12,colors=MUT)
note(ax,(k["plan"]-6,ax.get_ylim()[1]*.12),(111,ax.get_ylim()[1]*.74),f"Solo {k['prob_cumplir']*100:.0f}% llega al plan",RED,ha="left")
ax=panel(fig,bg,1084,370,776,530,"Sensibilidad: qué paquete mueve el plazo","Correlación con la duración total; equipos principales domina",pad=(260,86,80,34))
ax.barh(sens.paquete,sens["corr"],color=[RED if v>.5 else (AMB if v>.2 else BLUE) for v in sens["corr"]],height=.58)
for i,v in enumerate(sens["corr"]): ax.text(v+.015,i,f"{v:.2f}".replace(".",","),va="center",color=TXT,fontsize=13,fontweight="bold")
ax.set_xlim(0,.95); ax.set_xticks([]); ax.tick_params(labelsize=12.5,colors=TXT)
strip(bg,"Qué haría",f"1) Comprometer el P80 ({k['p80']:.0f} días).   2) Adelantar compra y seguimiento de equipos principales.   3) Contingencia en montaje mecánico.")
footer(bg,"Datos sintéticos (data/generate_data.py). Estimaciones de 3 puntos supuestas, distribución triangular, paquetes independientes y fases en serie; ver README.")
fig.savefig("dashboard/schedule_risk_dashboard.png",dpi=100,facecolor=BG)
