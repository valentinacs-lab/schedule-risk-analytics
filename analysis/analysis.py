"""Riesgo de cronograma: simulación Monte Carlo (10.000 corridas, distribución triangular). Fases en serie; paquetes de una misma fase en paralelo."""
import pandas as pd, numpy as np, json, sqlite3
d=pd.read_csv("data/paquetes.csv"); rng=np.random.default_rng(1010); N=10000
S=np.column_stack([rng.triangular(r.optimista,r.probable,r.pesimista,N) for r in d.itertuples()])
def total(durs):
    t=0
    for f,g in d.groupby("fase"): t=t+durs[:,list(g.index)].max(axis=1)
    return t
T=total(S)
mode=np.array([d.probable.values]); plan=float(total(mode)[0]); deadline=plan   # plazo comprometido = suma de los valores más probables en la ruta
# sensibilidad: correlación de cada paquete con la duración total
sens=pd.DataFrame({"paquete":d.paquete,"corr":[np.corrcoef(S[:,i],T)[0,1] for i in range(len(d))]}).sort_values("corr",ascending=False)
p50,p80,p95=np.percentile(T,[50,80,95]); k=dict(plan=plan,p50=float(p50),p80=float(p80),p95=float(p95),prob_cumplir=float((T<=deadline).mean()),media=float(T.mean()),
 colchon_p80=float(p80-plan),extra_pct=float(p80/plan-1))
# verificación cruzada: el plazo más probable en pandas coincide con la consulta SQL
con=sqlite3.connect(":memory:"); d.to_sql("paquetes",con,index=False)
sql_plan=pd.read_sql("select sum(m) p from (select fase,max(probable) m from paquetes group by fase)",con).p[0]
assert sql_plan==plan; print("SQL == pandas OK")
pd.DataFrame({"duracion":T}).to_csv("analysis/simulacion.csv",index=False); sens.to_csv("analysis/sensibilidad.csv",index=False); json.dump(k,open("analysis/kpis.json","w"),indent=1)
print(k); print(sens.round(3))
