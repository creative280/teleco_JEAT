INSERT INTO clientes (nombres, apellidos, cedula, telefono, email, direccion, fecha_registro) VALUES
('Laura Marcela', 'Rios Gomez', '1001001001', '3001112233', 'laura.rios@example.com', 'Calle 10 # 12-45, Cali', '2026-01-08 09:15:00'),
('Andres Felipe', 'Mora Salazar', '1001001002', '3012223344', 'andres.mora@example.com', 'Carrera 23 # 45-11, Palmira', '2026-01-16 10:20:00'),
('Camila', 'Torres Ruiz', '1001001003', '3023334455', 'camila.torres@example.com', 'Avenida 5 # 20-30, Cali', '2026-02-02 14:10:00'),
('Juan David', 'Perez Castro', '1001001004', '3034445566', 'juan.perez@example.com', 'Calle 80 # 9-12, Jamundi', '2026-02-17 08:40:00'),
('Sofia', 'Martinez Leon', '1001001005', '3045556677', 'sofia.martinez@example.com', 'Diagonal 15 # 7-80, Yumbo', '2026-03-04 11:00:00'),
('Mateo', 'Garcia Pena', '1001001006', '3056667788', 'mateo.garcia@example.com', 'Transversal 9 # 17-25, Cali', '2026-03-19 16:25:00'),
('Valentina', 'Herrera Diaz', '1001001007', '3067778899', 'valentina.herrera@example.com', 'Calle 33 # 21-60, Buga', '2026-04-01 13:30:00'),
('Daniel', 'Quintero Vega', '1001001008', '3078889900', 'daniel.quintero@example.com', 'Carrera 4 # 44-10, Tulua', '2026-04-12 09:05:00')
ON CONFLICT (cedula) DO NOTHING;

INSERT INTO vendedores (nombres, apellidos, telefono, email, fecha_ingreso) VALUES
('Natalia', 'Cortes', '3101111111', 'natalia.cortes@telecojeat.com', '2025-08-10'),
('Sebastian', 'Lopez', '3102222222', 'sebastian.lopez@telecojeat.com', '2025-09-01'),
('Mariana', 'Ospina', '3103333333', 'mariana.ospina@telecojeat.com', '2026-01-15')
ON CONFLICT (email) DO NOTHING;

INSERT INTO planes (nombre_plan, tipo_servicio, velocidad_mbps, canales_tv, minutos, precio_mensual, activo) VALUES
('Fibra Hogar 100', 'Internet', 100, 0, 0, 85000, TRUE),
('Fibra Hogar 300', 'Internet', 300, 0, 0, 125000, TRUE),
('TV Familiar HD', 'Television', 0, 110, 0, 72000, TRUE),
('Telefonia Local Plus', 'Telefonia', 0, 0, 1000, 45000, TRUE),
('Duo Internet TV', 'Duo', 200, 90, 0, 150000, TRUE),
('Triple Play Premium', 'Triple Play', 500, 160, 2000, 210000, TRUE)
ON CONFLICT (nombre_plan) DO NOTHING;

INSERT INTO contratos (id_cliente, id_plan, id_vendedor, fecha_inicio, fecha_fin, estado) VALUES
(1, 1, 1, '2026-01-10', NULL, 'Activo'),
(2, 2, 2, '2026-01-20', NULL, 'Activo'),
(3, 5, 1, '2026-02-05', NULL, 'Activo'),
(4, 6, 3, '2026-02-20', NULL, 'Suspendido'),
(5, 3, 2, '2026-03-07', NULL, 'Activo'),
(6, 4, 3, '2026-03-21', NULL, 'Activo'),
(7, 6, 1, '2026-04-03', NULL, 'Activo'),
(8, 2, 2, '2026-04-15', NULL, 'Cancelado');

INSERT INTO instalaciones (id_contrato, fecha_programada, fecha_instalacion, tecnico, estado) VALUES
(1, '2026-01-11', '2026-01-11', 'Carlos Medina', 'Instalada'),
(2, '2026-01-21', '2026-01-22', 'Julian Rojas', 'Instalada'),
(3, '2026-02-06', '2026-02-06', 'Carlos Medina', 'Instalada'),
(4, '2026-02-22', '2026-02-24', 'Paula Nieto', 'Instalada'),
(5, '2026-03-08', '2026-03-08', 'Julian Rojas', 'Instalada'),
(6, '2026-03-22', '2026-03-23', 'Paula Nieto', 'Instalada'),
(7, '2026-04-04', NULL, 'Carlos Medina', 'Programada'),
(8, '2026-04-16', NULL, 'Julian Rojas', 'Cancelada');

INSERT INTO facturas (id_contrato, fecha_factura, fecha_vencimiento, valor_total, estado_pago) VALUES
(1, '2026-01-30', '2026-02-10', 85000, 'Pagada'),
(2, '2026-01-30', '2026-02-10', 125000, 'Pagada'),
(1, '2026-02-28', '2026-03-10', 85000, 'Pagada'),
(2, '2026-02-28', '2026-03-10', 125000, 'Pagada'),
(3, '2026-02-28', '2026-03-10', 150000, 'Pagada'),
(4, '2026-03-30', '2026-04-10', 210000, 'Vencida'),
(5, '2026-03-30', '2026-04-10', 72000, 'Pagada'),
(6, '2026-03-30', '2026-04-10', 45000, 'Pendiente'),
(7, '2026-04-30', '2026-05-10', 210000, 'Pendiente'),
(8, '2026-04-30', '2026-05-10', 125000, 'Anulada'),
(1, '2026-05-20', '2026-05-30', 85000, 'Pagada'),
(3, '2026-05-20', '2026-05-30', 150000, 'Pendiente');

INSERT INTO pagos (id_factura, fecha_pago, valor_pagado, metodo_pago) VALUES
(1, '2026-02-02 09:30:00', 85000, 'PSE'),
(2, '2026-02-03 11:15:00', 125000, 'Transferencia'),
(3, '2026-03-03 15:45:00', 85000, 'Nequi'),
(4, '2026-03-05 08:10:00', 125000, 'Tarjeta'),
(5, '2026-03-06 13:50:00', 150000, 'PSE'),
(7, '2026-04-03 10:25:00', 72000, 'Efectivo'),
(11, '2026-05-22 09:45:00', 85000, 'Transferencia');

INSERT INTO tickets_soporte (id_cliente, asunto, descripcion, fecha_creacion, estado) VALUES
(1, 'Intermitencia de internet', 'El cliente reporta cortes intermitentes durante la noche.', '2026-02-12 08:40:00', 'Cerrado'),
(2, 'Solicitud cambio de plan', 'Cliente solicita migrar a plan de mayor velocidad.', '2026-03-01 10:00:00', 'En proceso'),
(4, 'Factura vencida', 'Cliente pide revision de factura marcada como vencida.', '2026-04-12 16:30:00', 'Abierto'),
(6, 'Falla telefonia', 'No puede realizar llamadas locales desde la linea fija.', '2026-04-19 09:20:00', 'Abierto'),
(7, 'Instalacion pendiente', 'Cliente consulta fecha estimada de instalacion.', '2026-04-25 12:10:00', 'En proceso');
