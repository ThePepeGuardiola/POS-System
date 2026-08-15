import sqlite3

class Scheme:
    def __init__(self):
        self.connection = sqlite3.connect("pos_system.db")
        self.cursor = self.connection.cursor()

    def create_scheme(self):
        self.cursor.execute("PRAGMA foreign_keys = ON;")

        self.cursor.executescript(
            """
            CREATE TABLE IF NOT EXISTS clientes (
                id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
                tipo_cliente TEXT NOT NULL CHECK(tipo_cliente IN ('Persona', 'Empresa')),
                nombre TEXT NOT NULL,
                razon_social TEXT UNIQUE,
                rnc TEXT UNIQUE NOT NULL,
                telefono TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE,
                calle TEXT,
                sector TEXT,
                ciudad TEXT,
                codigo_postal TEXT,
                fecha_cumpleanos TEXT,
                metodo_pago_preferido TEXT CHECK(metodo_pago_preferido IN ('Efectivo', 'Tarjeta', 'Transferencia', 'NFC', 'Credito')),
                notas_preferencias TEXT,
                fecha_registro TEXT NOT NULL
            );
            
            CREATE TABLE IF NOT EXISTS empleados (
                id_empleado INTEGER PRIMARY KEY AUTOINCREMENT,
                tipo_empleado TEXT NOT NULL CHECK(tipo_empleado IN ('Administrador', 'Operador', 'Usuario', 'Invitado')),
                nombres TEXT NOT NULL,
                apellidos TEXT NOT NULL,
                rnc TEXT UNIQUE NOT NULL,
                telefono TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                calle TEXT,
                sector TEXT,
                ciudad TEXT,
                codigo_postal TEXT,
                cargo TEXT NOT NULL CHECK(cargo IN ('Gerente', 'Vendedor', 'Asesor', 'Cajero', 'Almacenero', 'Repartidor')),
                sucursal_asignada TEXT NOT NULL,
                turno TEXT NOT NULL CHECK(turno IN ('Matutino', 'Vespertino', 'Nocturno')),
                distribucion_semanal TEXT NOT NULL CHECK(distribucion_semanal IN ('Tipica', 'Weekend', 'Completa')),
                hora_entrada TEXT NOT NULL,
                hora_salida TEXT NOT NULL,
                porcentaje_comision REAL NOT NULL,
                cuenta_bancaria TEXT UNIQUE NOT NULL,
                clave_acceso TEXT NOT NULL,
                fecha_registro TEXT NOT NULL
            );
            
            CREATE TABLE IF NOT EXISTS proveedores (
                id_proveedor INTEGER PRIMARY KEY AUTOINCREMENT,
                tipo_proveedor TEXT NOT NULL CHECK(tipo_proveedor IN ('Persona', 'Empresa')),
                nombre TEXT NOT NULL,
                razon_social TEXT UNIQUE,
                rnc TEXT UNIQUE NOT NULL,
                telefono TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                direccion_fiscal TEXT NOT NULL,
                fecha_registro TEXT NOT NULL
            );
            
            CREATE TABLE IF NOT EXISTS productos (
                codigo_producto INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                categoria TEXT NOT NULL,
                marca TEXT NOT NULL,
                unidad_medida TEXT NOT NULL,
                precio_venta REAL NOT NULL,
                precio_compra REAL NOT NULL,
                descuento REAL,
                impuesto REAL,
                stock_actual INTEGER NOT NULL,
                stock_minimo INTEGER NOT NULL,
                stock_maximo INTEGER NOT NULL,
                imagen BLOB,
                fecha_registro TEXT NOT NULL
            );
            
            CREATE TABLE IF NOT EXISTS facturas (
                id_factura INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cliente INTEGER NOT NULL,
                id_empleado INTEGER NOT NULL,
                fecha_emision TEXT NOT NULL,
                fecha_vencimiento TEXT,
                metodo_pago TEXT NOT NULL CHECK(metodo_pago IN ('Efectivo', 'Tarjeta', 'Transferencia', 'NFC', 'Credito')),
                subtotal REAL NOT NULL,
                descuento REAL,
                impuesto REAL,
                total REAL NOT NULL,
                dias_credito INTEGER,
                estado_factura TEXT NOT NULL CHECK(estado_factura IN ('Pendiente', 'Pagada', 'Anulada')),
                FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente),
                FOREIGN KEY (id_empleado) REFERENCES empleados(id_empleado)
            );
            
            CREATE TABLE IF NOT EXISTS detalles_factura (
                id_detalle_factura INTEGER PRIMARY KEY AUTOINCREMENT,
                id_factura INTEGER NOT NULL,
                codigo_producto INTEGER NOT NULL,
                cantidad_vendida INTEGER NOT NULL,
                precio_unitario REAL NOT NULL,
                subtotal REAL NOT NULL,
                descuento REAL,
                impuesto REAL,
                total REAL NOT NULL,
                FOREIGN KEY (id_factura) REFERENCES facturas(id_factura),
                FOREIGN KEY (codigo_producto) REFERENCES productos(codigo_producto)
            );
            
            CREATE TABLE IF NOT EXISTS ordenes_compra (
                id_orden INTEGER PRIMARY KEY AUTOINCREMENT,
                id_proveedor INTEGER NOT NULL,
                id_empleado INTEGER NOT NULL,
                fecha_emision TEXT NOT NULL,
                fecha_vencimiento TEXT,
                fecha_entrega TEXT NOT NULL,
                direccion_envio TEXT NOT NULL,
                metodo_pago TEXT NOT NULL,
                subtotal REAL NOT NULL,
                descuento_aplicable REAL,
                impuesto_aplicable REAL,
                total REAL NOT NULL,
                dias_credito INTEGER NOT NULL,
                estado_orden TEXT NOT NULL CHECK(estado_orden IN ('Pendiente', 'Recibida', 'Cancelada')),
                FOREIGN KEY (id_proveedor) REFERENCES proveedores(id_proveedor),
                FOREIGN KEY (id_empleado) REFERENCES empleados(id_empleado)
            );
            
            CREATE TABLE IF NOT EXISTS detalles_orden (
                id_detalle_orden INTEGER PRIMARY KEY AUTOINCREMENT,
                id_orden INTEGER NOT NULL,
                codigo_producto INTEGER NOT NULL,
                cantidad_comprada INTEGER NOT NULL,
                precio_unitario REAL NOT NULL,
                subtotal REAL NOT NULL,
                descuento_aplicable REAL,
                impuesto_aplicable REAL,
                total REAL NOT NULL,
                FOREIGN KEY (id_orden) REFERENCES ordenes_compra(id_orden),
                FOREIGN KEY (codigo_producto) REFERENCES productos(codigo_producto)
            );
            
            CREATE TABLE IF NOT EXISTS cuentas_cobrar (
                id_cuenta_cobrar INTEGER PRIMARY KEY AUTOINCREMENT,
                id_factura INTEGER UNIQUE NOT NULL,
                id_cliente INTEGER NOT NULL,
                monto_total REAL NOT NULL,
                saldo_pendiente REAL NOT NULL,
                limite_credito REAL NOT NULL,
                estado_cuenta TEXT NOT NULL CHECK(estado_cuenta IN ('Pendiente', 'Parcial', 'Pagada', 'Vencida')),
                FOREIGN KEY (id_factura) REFERENCES facturas(id_factura),
                FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
            );
            
            CREATE TABLE IF NOT EXISTS historiales_cobros (
                id_historial_cobro INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cuenta_cobrar INTEGER NOT NULL,
                monto REAL NOT NULL,
                fecha_cobro TEXT NOT NULL,
                metodo_pago TEXT NOT NULL CHECK(metodo_pago IN ('Efectivo', 'Tarjeta', 'Transferencia', 'NFC', 'Credito')),
                FOREIGN KEY (id_cuenta_cobrar) REFERENCES cuentas_cobrar(id_cuenta_cobrar)
            );
            
            CREATE TABLE IF NOT EXISTS cuentas_pagar (
                id_cuenta_pagar INTEGER PRIMARY KEY AUTOINCREMENT,
                id_orden INTEGER UNIQUE NOT NULL,
                id_proveedor INTEGER NOT NULL,
                monto_total REAL NOT NULL,
                saldo_pendiente REAL NOT NULL,
                limite_credito REAL NOT NULL,
                estado_cuenta TEXT NOT NULL CHECK(estado_cuenta IN ('Pendiente', 'Parcial', 'Pagada', 'Vencida')),
                FOREIGN KEY (id_orden) REFERENCES ordenes_compra(id_orden),
                FOREIGN KEY (id_proveedor) REFERENCES proveedores(id_proveedor)
            );
            
            CREATE TABLE IF NOT EXISTS historiales_pagos (
                id_historial_pago INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cuenta_pagar INTEGER NOT NULL,
                monto REAL NOT NULL,
                fecha_pago TEXT NOT NULL,
                metodo_pago TEXT NOT NULL CHECK(metodo_pago IN ('Efectivo', 'Tarjeta', 'Transferencia', 'NFC', 'Credito')),
                FOREIGN KEY (id_cuenta_pagar) REFERENCES cuentas_pagar(id_cuenta_pagar)
            );
            """
        )

        self.connection.commit()
        self.connection.close()
        print("¡Database and tables created successfully!")