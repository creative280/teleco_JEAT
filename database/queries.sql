-- Consultas utiles para validacion academica y reportes.

-- Clientes con contrato activo.
SELECT c.id_cliente, c.nombres, c.apellidos, p.nombre_plan, co.estado
FROM clientes c
JOIN contratos co ON co.id_cliente = c.id_cliente
JOIN planes p ON p.id_plan = co.id_plan
WHERE co.estado = 'Activo'
ORDER BY c.id_cliente;

-- Facturacion mensual.
SELECT
    EXTRACT(YEAR FROM fecha_factura) AS anio,
    EXTRACT(MONTH FROM fecha_factura) AS mes,
    SUM(valor_total) AS total_facturado
FROM facturas
GROUP BY anio, mes
ORDER BY anio, mes;

-- Pagos por metodo.
SELECT metodo_pago, COUNT(*) AS cantidad, SUM(valor_pagado) AS total
FROM pagos
GROUP BY metodo_pago
ORDER BY total DESC;

-- Tickets por estado.
SELECT estado, COUNT(*) AS cantidad
FROM tickets_soporte
GROUP BY estado
ORDER BY cantidad DESC;
