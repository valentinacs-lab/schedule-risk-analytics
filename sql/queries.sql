-- Duración más probable de la ruta (suma del máximo por fase)
SELECT SUM(m) AS plazo_probable FROM (SELECT fase, MAX(probable) AS m FROM paquetes GROUP BY fase);
