"""Estimaciones de 3 puntos SINTÉTICAS (optimista, más probable, pesimista) de un proyecto industrial ficticio. Días calendario."""
import pandas as pd
rows=[("Ingeniería de detalle",1,"Ingeniería",18,22,34),("Estructura metálica",2,"Fabricación y compras",30,36,58),("Equipos principales",2,"Fabricación y compras",40,48,84),("Refractario y aislamiento",2,"Fabricación y compras",28,34,62),
("Montaje mecánico",3,"Montaje",24,30,50),("Montaje eléctrico e instrumentación",3,"Montaje",20,26,38),("Pruebas y precomisionamiento",4,"Pruebas",10,14,24),("Puesta en marcha",5,"Puesta en marcha",7,10,18)]
pd.DataFrame(rows,columns=["paquete","fase","nombre_fase","optimista","probable","pesimista"]).to_csv("data/paquetes.csv",index=False)
