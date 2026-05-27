CREATE TABLE IF NOT EXISTS clientes (
    id_cliente SERIAL PRIMARY KEY,
    nombres VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    cedula VARCHAR(20) NOT NULL UNIQUE,
    telefono VARCHAR(20),
    email VARCHAR(120) UNIQUE,
    direccion TEXT,
    fecha_registro TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS vendedores (
    id_vendedor SERIAL PRIMARY KEY,
    nombres VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    telefono VARCHAR(20),
    email VARCHAR(120) UNIQUE,
    fecha_ingreso DATE NOT NULL DEFAULT CURRENT_DATE
);

CREATE TABLE IF NOT EXISTS planes (
    id_plan SERIAL PRIMARY KEY,
    nombre_plan VARCHAR(100) NOT NULL UNIQUE,
    tipo_servicio VARCHAR(20) NOT NULL CHECK (tipo_servicio IN ('Internet', 'Television', 'Telefonia', 'Triple Play', 'Duo')),
    velocidad_mbps INTEGER NOT NULL DEFAULT 0 CHECK (velocidad_mbps >= 0),
    canales_tv INTEGER NOT NULL DEFAULT 0 CHECK (canales_tv >= 0),
    minutos INTEGER NOT NULL DEFAULT 0 CHECK (minutos >= 0),
    precio_mensual DECIMAL(12,2) NOT NULL CHECK (precio_mensual > 0),
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS contratos (
    id_contrato SERIAL PRIMARY KEY,
    id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente) ON DELETE RESTRICT,
    id_plan INTEGER NOT NULL REFERENCES planes(id_plan) ON DELETE RESTRICT,
    id_vendedor INTEGER NOT NULL REFERENCES vendedores(id_vendedor) ON DELETE RESTRICT,
    fecha_inicio DATE NOT NULL DEFAULT CURRENT_DATE,
    fecha_fin DATE,
    estado VARCHAR(20) NOT NULL DEFAULT 'Activo' CHECK (estado IN ('Activo', 'Suspendido', 'Cancelado', 'Finalizado'))
);

CREATE TABLE IF NOT EXISTS instalaciones (
    id_instalacion SERIAL PRIMARY KEY,
    id_contrato INTEGER NOT NULL REFERENCES contratos(id_contrato) ON DELETE CASCADE,
    fecha_programada DATE NOT NULL,
    fecha_instalacion DATE,
    tecnico VARCHAR(100) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'Programada' CHECK (estado IN ('Programada', 'En proceso', 'Instalada', 'Reprogramada', 'Cancelada'))
);

CREATE TABLE IF NOT EXISTS facturas (
    id_factura SERIAL PRIMARY KEY,
    id_contrato INTEGER NOT NULL REFERENCES contratos(id_contrato) ON DELETE CASCADE,
    fecha_factura DATE NOT NULL DEFAULT CURRENT_DATE,
    fecha_vencimiento DATE NOT NULL,
    valor_total DECIMAL(12,2) NOT NULL CHECK (valor_total >= 0),
    estado_pago VARCHAR(20) NOT NULL DEFAULT 'Pendiente' CHECK (estado_pago IN ('Pendiente', 'Pagada', 'Vencida', 'Anulada'))
);

CREATE TABLE IF NOT EXISTS pagos (
    id_pago SERIAL PRIMARY KEY,
    id_factura INTEGER NOT NULL REFERENCES facturas(id_factura) ON DELETE CASCADE,
    fecha_pago TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    valor_pagado DECIMAL(12,2) NOT NULL CHECK (valor_pagado > 0),
    metodo_pago VARCHAR(30) NOT NULL CHECK (metodo_pago IN ('Efectivo', 'Transferencia', 'Tarjeta', 'PSE', 'Nequi', 'Daviplata'))
);

CREATE TABLE IF NOT EXISTS tickets_soporte (
    id_ticket SERIAL PRIMARY KEY,
    id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente) ON DELETE CASCADE,
    asunto VARCHAR(200) NOT NULL,
    descripcion TEXT NOT NULL,
    fecha_creacion TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    estado VARCHAR(20) NOT NULL DEFAULT 'Abierto' CHECK (estado IN ('Abierto', 'En proceso', 'Cerrado', 'Cancelado'))
);

CREATE INDEX IF NOT EXISTS idx_contratos_cliente ON contratos(id_cliente);
CREATE INDEX IF NOT EXISTS idx_contratos_plan ON contratos(id_plan);
CREATE INDEX IF NOT EXISTS idx_contratos_estado ON contratos(estado);
CREATE INDEX IF NOT EXISTS idx_facturas_contrato ON facturas(id_contrato);
CREATE INDEX IF NOT EXISTS idx_facturas_estado_pago ON facturas(estado_pago);
CREATE INDEX IF NOT EXISTS idx_pagos_factura ON pagos(id_factura);
CREATE INDEX IF NOT EXISTS idx_tickets_cliente ON tickets_soporte(id_cliente);
CREATE INDEX IF NOT EXISTS idx_tickets_estado ON tickets_soporte(estado);
