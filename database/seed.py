import sqlite3
from datetime import datetime

class Seed:
    def __init__(self):
        self.connection = sqlite3.connect("pos_system.db")
        self.cursor = self.connection.cursor()
        self.current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def seed_data(self):
        clientes_data = [
            ('Empresa', 'Constructora Global', 'Constructora Global S.A.', '131098765', '809-555-0101', 'compras@global.com', 'Av. Winston Churchill', 'Piantini', 'Santo Domingo', '10148', None, 'Transferencia', 'Cliente VIP', self.current_time),
            ('Persona', 'Juan Pérez', None, '001-1234567-8', '829-555-0102', 'juan.perez@email.com', 'Calle 1', 'Ensanche Naco', 'Santo Domingo', '10122', '1985-05-12', 'Tarjeta', 'Prefiere factura con comprobante', self.current_time),
            ('Persona', 'María Rodríguez', None, '001-9876543-2', '849-555-0103', 'mrodriguez@email.com', 'Calle Sol', 'Los Cacicazgos', 'Santo Domingo', '10111', '1990-10-25', 'Efectivo', '', self.current_time),
            ('Empresa', 'Ferretería El Tornillo', 'El Tornillo SRL', '101928374', '809-555-0104', 'ventas@eltornillo.com', 'Av. Duarte', 'Villa Consuelo', 'Santo Domingo', '10203', None, 'Credito', 'Crédito a 30 días', self.current_time),
            ('Persona', 'Carlos Mendoza', None, '001-5556667-1', '829-555-0105', 'cmendoza@email.com', 'Residencial Las Palmas', 'Herrera', 'Santo Domingo', '10902', '1978-03-08', 'Efectivo', '', self.current_time),
            ('Empresa', 'Ingeniería & Diseños RD', 'Ing & Dis SRL', '131445566', '809-555-0106', 'info@ingdisenos.do', 'Calle B', 'Evaristo Morales', 'Santo Domingo', '10147', None, 'Transferencia', '', self.current_time),
            ('Persona', 'Pedro Almonte', None, '031-1122334-5', '849-555-0107', 'palmonte@email.com', 'Av. Estrella Sadhalá', 'Los Jardines', 'Santiago', '51000', '1982-11-30', 'Tarjeta', '', self.current_time),
            ('Empresa', 'Inversiones Metálicas', 'Inv Metálicas EIRL', '102998877', '809-555-0108', 'contacto@invmetalicas.com', 'Zona Industrial', 'Herrera', 'Santo Domingo', '10904', None, 'Credito', 'Crédito a 15 días', self.current_time),
            ('Persona', 'Sofía Martínez', None, '002-3344556-7', '829-555-0109', 'smartinez@email.com', 'Calle Las Rosas', 'Gascue', 'Santo Domingo', '10205', '1995-07-19', 'NFC', '', self.current_time),
            ('Empresa', 'Plomería Express', 'Plomexpress SRL', '130223344', '809-555-0110', 'servicios@plomexpress.do', 'Av. Rómulo Betancourt', 'Bella Vista', 'Santo Domingo', '10112', None, 'Transferencia', '', self.current_time),
            ('Persona', 'Julio Vargas', None, '047-9988776-5', '849-555-0111', 'jvargas@email.com', 'Calle Central', 'Los Alcarrizos', 'Santo Domingo', '10901', '1988-02-14', 'Efectivo', '', self.current_time),
            ('Persona', 'Patricia Gómez', None, '001-2233445-6', '829-555-0112', 'pgomez@email.com', 'Residencial Alameda', 'Alameda', 'Santo Domingo', '10905', '1992-09-05', 'Tarjeta', '', self.current_time),
            ('Empresa', 'Taller Automotriz Ruiz', 'Hermanos Ruiz SRL', '131556677', '809-555-0113', 'tallerruiz@email.com', 'Av. 27 de Febrero', 'Mirador Sur', 'Santo Domingo', '10114', None, 'Transferencia', '', self.current_time),
            ('Persona', 'Aníbal Ruiz', None, '001-4455667-8', '849-555-0114', 'aruiz@email.com', 'Calle 10', 'Cristo Rey', 'Santo Domingo', '10408', '1975-12-01', 'Efectivo', '', self.current_time),
            ('Empresa', 'Mantenimiento Institucional', 'Mant Inst SRL', '101334455', '809-555-0115', 'pagos@mantinst.do', 'Av. Independencia', 'Zona Universitaria', 'Santo Domingo', '10103', None, 'Credito', 'Crédito a 45 días', self.current_time)
        ]

        empleados_data = [
            ('Administrador', 'David', 'Guerrero', '001-2223334-5', '809-666-0001', 'david.g@ferresystem.do', 'Av. Sarasota', 'Bella Vista', 'Santo Domingo', '10112', 'Gerente', 'S.D. Central', 'Matutino', 'Completa', '08:00', '17:00', 0.0, 'BHD-123456789', 'admin123', self.current_time),
            ('Operador', 'Rosa', 'Méndez', '001-5554443-2', '809-666-0002', 'rosa.m@ferresystem.do', 'Calle 4', 'Los Mina', 'Santo Domingo', '11503', 'Vendedor', 'S.D. Central', 'Matutino', 'Tipica', '08:00', '17:00', 2.5, 'POP-987654321', 'vendedor01', self.current_time),
            ('Usuario', 'Jhon', 'Chauhan', '001-9998887-6', '809-666-0003', 'jhon.c@ferresystem.do', 'Av. Anacaona', 'Mirador Sur', 'Santo Domingo', '10114', 'Cajero', 'S.D. Central', 'Vespertino', 'Tipica', '13:00', '21:00', 1.0, 'BHD-456789123', 'caja01', self.current_time),
            ('Operador', 'Carlos', 'Ortiz', '001-1112223-4', '809-666-0004', 'carlos.o@ferresystem.do', 'Calle 8', 'Villa Mella', 'Santo Domingo', '11201', 'Almacenero', 'S.D. Central', 'Matutino', 'Tipica', '07:00', '16:00', 0.0, 'POP-321654987', 'almacen01', self.current_time),
            ('Usuario', 'Sandra', 'Pérez', '001-4445556-7', '809-666-0005', 'sandra.p@ferresystem.do', 'Res. Las Palmas', 'Herrera', 'Santo Domingo', '10902', 'Cajero', 'Santiago S.', 'Vespertino', 'Weekend', '12:00', '20:00', 1.0, 'BHD-789123456', 'caja02', self.current_time),
            ('Operador', 'Manuel', 'Rivas', '031-7778889-0', '809-666-0006', 'manuel.r@ferresystem.do', 'Calle Principal', 'Los Jardines', 'Santiago', '51000', 'Vendedor', 'Santiago S.', 'Matutino', 'Tipica', '08:00', '17:00', 2.5, 'POP-147258369', 'vendedor02', self.current_time),
            ('Administrador', 'Patricia', 'Lora', '031-0001112-3', '809-666-0007', 'patricia.l@ferresystem.do', 'Av. 27 de Febrero', 'Centro', 'Santiago', '51001', 'Gerente', 'Santiago S.', 'Matutino', 'Completa', '08:00', '17:00', 0.0, 'BHD-258369147', 'gerente02', self.current_time),
            ('Operador', 'Héctor', 'Jiménez', '047-3332221-0', '809-666-0008', 'hector.j@ferresystem.do', 'Sector Sur', 'Bonao', 'Monseñor Nouel', '42000', 'Repartidor', 'S.D. Central', 'Matutino', 'Tipica', '07:00', '16:00', 0.5, 'POP-369147258', 'reparto01', self.current_time),
            ('Usuario', 'Luisanna', 'Medina', '001-6667778-9', '809-666-0009', 'luisanna.m@ferresystem.do', 'Ens. Ozama', 'SDE', 'Santo Domingo', '11604', 'Cajero', 'S.D. Central', 'Matutino', 'Tipica', '08:00', '17:00', 1.0, 'BHD-951753486', 'caja03', self.current_time),
            ('Operador', 'Roberto', 'Gómez', '001-8889990-1', '809-666-0010', 'roberto.g@ferresystem.do', 'Arroyo Hondo', 'D.N.', 'Santo Domingo', '10602', 'Asesor', 'S.D. Central', 'Vespertino', 'Completa', '10:00', '19:00', 3.0, 'POP-753159486', 'asesor01', self.current_time),
            ('Operador', 'Félix', 'Cuevas', '001-2345678-9', '809-666-0011', 'felix.c@ferresystem.do', 'Gazcue', 'D.N.', 'Santo Domingo', '10205', 'Almacenero', 'Santiago S.', 'Nocturno', 'Tipica', '20:00', '05:00', 0.0, 'BHD-159482736', 'almacen02', self.current_time),
            ('Usuario', 'Yolanda', 'Castro', '031-8765432-1', '809-666-0012', 'yolanda.c@ferresystem.do', 'Gurabo', 'Norte', 'Santiago', '51002', 'Cajero', 'Santiago S.', 'Matutino', 'Tipica', '08:00', '17:00', 1.0, 'POP-486159753', 'caja04', self.current_time),
            ('Operador', 'Pedro', 'Vargas', '001-1357924-6', '809-666-0013', 'pedro.v@ferresystem.do', 'Los Prados', 'D.N.', 'Santo Domingo', '10131', 'Repartidor', 'Santiago S.', 'Vespertino', 'Tipica', '12:00', '20:00', 0.5, 'BHD-264859173', 'reparto02', self.current_time),
            ('Administrador', 'Diana', 'Espinal', '001-2468135-7', '809-666-0014', 'diana.e@ferresystem.do', 'Naco', 'D.N.', 'Santo Domingo', '10122', 'Gerente', 'La Vega E.', 'Matutino', 'Completa', '08:00', '17:00', 0.0, 'POP-731958462', 'gerente03', self.current_time),
            ('Operador', 'Andrés', 'Nuñez', '047-9182736-4', '809-666-0015', 'andres.n@ferresystem.do', 'Centro', 'La Vega', 'La Vega', '41000', 'Vendedor', 'La Vega E.', 'Matutino', 'Tipica', '08:00', '17:00', 2.5, 'BHD-826473159', 'vendedor03', self.current_time)
        ]

        proveedores_data = [
            ('Empresa', 'Ferretera Americana', 'Americana V&S SRL', '101223344', '809-555-9001', 'ventas@americana.do', 'Av. San Martín #15', self.current_time),
            ('Empresa', 'Cemex Dominicana', 'Cemex Dominicana SA', '130112233', '809-555-9002', 'pedidos@cemex.com.do', 'Av. Winston Churchill #1099', self.current_time),
            ('Empresa', 'Pinturas Popular', 'Industrias Tucán SRL', '101445566', '809-555-9003', 'distribucion@popular.do', 'Zona Industrial de Herrera', self.current_time),
            ('Empresa', 'Acero Gerdau Metaldom', 'Gerdau Metaldom SA', '131556677', '809-555-9004', 'comercial@metaldom.do', 'Autopista 30 de Mayo', self.current_time),
            ('Empresa', 'Plásticos Placom', 'Placom SRL', '101778899', '809-555-9005', 'ventas@placom.com', 'Calle Central, Los Alcarrizos', self.current_time),
            ('Empresa', 'Herramientas Truper', 'Truper Caribe SRL', '130990011', '809-555-9006', 'caribe@truper.com', 'Av. Luperón #44', self.current_time),
            ('Empresa', 'Fischer Tornillos', 'Fischer Fixings RD', '101334455', '809-555-9007', 'info@fischer.do', 'Ensanche La Fe', self.current_time),
            ('Empresa', 'Cables Excel', 'Excel Eléctrica SA', '131223344', '809-555-9008', 'ventas@cablesexcel.com', 'Haina Oriental', self.current_time),
            ('Empresa', 'Distribuidora Durman', 'Durman Esquivel RD', '101667788', '809-555-9009', 'tubos@durman.do', 'Santo Domingo Este', self.current_time),
            ('Empresa', 'Giacomini Plomería', 'Giacomini Latam SRL', '130556677', '809-555-9010', 'latam@giacomini.com', 'Piantini #10', self.current_time),
            ('Empresa', 'Sherwin Williams', 'Sherwin Williams Caribe', '101889900', '809-555-9011', 'pedidos@sherwin.com.do', 'Av. John F. Kennedy', self.current_time),
            ('Empresa', 'Maderas del Norte', 'Maderera Cibao EIRL', '131112233', '809-555-9012', 'ventas@maderascibao.com', 'Santiago de los Caballeros', self.current_time),
            ('Empresa', 'Iluminación Philips', 'Philips Dominicana SA', '101445577', '809-555-9013', 'luces@philips.do', 'Torre Empresarial Blue Mall', self.current_time),
            ('Empresa', 'Lanco Adhesivos', 'Lanco Dominicana', '130223355', '809-555-9014', 'pedidos@lanco.com.do', 'Parque Industrial PIISA', self.current_time),
            ('Empresa', 'Equipos Stanley', 'Stanley Black&Decker RD', '101667799', '809-555-9015', 'herramientas@sbdinc.com', 'Av. 27 de Febrero #232', self.current_time)
        ]

        productos_data = [
            ('Martillo de Uña 16oz', 'Martillo con mango de fibra de vidrio', 'Herramientas', 'Stanley', 'Unidad', 450.00, 310.00, 0.0, 18.0, 45, 10, 100, None, self.current_time),
            ('Tornillos de Anclaje 3/8', 'Caja de 100 unidades', 'Tornillería', 'Fischer', 'Caja', 850.00, 500.00, 0.0, 18.0, 20, 5, 50, None, self.current_time),
            ('Cemento Gris Portland', 'Funda de 42.5 kg', 'Materiales', 'Cemex', 'Funda', 420.00, 360.00, 5.0, 18.0, 150, 50, 500, None, self.current_time),
            ('Pintura Acrílica Blanca', 'Cubeta de 5 galones', 'Pinturas', 'Popular', 'Cubeta', 3500.00, 2600.00, 10.0, 18.0, 30, 10, 80, None, self.current_time),
            ('Cable Eléctrico THHN #12', 'Rollo de 100 metros color rojo', 'Electricidad', 'Excel', 'Rollo', 2800.00, 1950.00, 0.0, 18.0, 40, 15, 120, None, self.current_time),
            ('Tubo PVC Sanitario 3 pulg', 'Tubo de 10 pies de largo', 'Plomería', 'Durman', 'Unidad', 320.00, 210.00, 0.0, 18.0, 200, 50, 400, None, self.current_time),
            ('Llave de Paso 1/2 Bronce', 'Llave de compuerta', 'Plomería', 'Giacomini', 'Unidad', 480.00, 320.00, 0.0, 18.0, 60, 20, 150, None, self.current_time),
            ('Cinta Métrica 8m', 'Cinta reforzada antichoque', 'Herramientas', 'Truper', 'Unidad', 350.00, 220.00, 0.0, 18.0, 85, 15, 200, None, self.current_time),
            ('Varilla Corrugada 3/8', 'Varilla de acero de 20 pies', 'Materiales', 'Gerdau', 'Quintal', 2800.00, 2400.00, 0.0, 18.0, 100, 30, 300, None, self.current_time),
            ('Galón Masilla Acrílica', 'Para corrección de imperfecciones', 'Pinturas', 'Sherwin', 'Galón', 850.00, 580.00, 0.0, 18.0, 45, 10, 100, None, self.current_time),
            ('Taladro Percutor 1/2', 'Taladro industrial 700W', 'Equipos', 'Stanley', 'Unidad', 4500.00, 3100.00, 15.0, 18.0, 12, 3, 30, None, self.current_time),
            ('Pegamento PVC 1/4 Galón', 'Cemento solvente transparente', 'Plomería', 'Lanco', 'Unidad', 420.00, 280.00, 0.0, 18.0, 70, 20, 150, None, self.current_time),
            ('Bombillo LED 12W', 'Luz blanca 6500K', 'Electricidad', 'Philips', 'Unidad', 120.00, 75.00, 0.0, 18.0, 300, 50, 1000, None, self.current_time),
            ('Madera Pino Tratado 2x4', 'Pieza de 10 pies de largo', 'Madera', 'Norte', 'Pieza', 450.00, 310.00, 0.0, 18.0, 120, 40, 400, None, self.current_time),
            ('Juego de Destornilladores', '6 piezas magnéticas', 'Herramientas', 'Truper', 'Juego', 650.00, 410.00, 0.0, 18.0, 35, 10, 80, None, self.current_time)
        ]

        try:
            self.cursor.execute("SELECT COUNT(*) FROM clientes")
            clients_rows = self.cursor.fetchone()[0]

            if clients_rows == 0:
                self.cursor.executemany("""
                    INSERT INTO clientes (tipo_cliente, nombre, razon_social, rnc, telefono, email, calle, sector, ciudad, codigo_postal, fecha_cumpleanos, metodo_pago_preferido, notas_preferencias, fecha_registro) 
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, clientes_data)

            self.cursor.execute("SELECT COUNT(*) FROM empleados")
            employees_rows = self.cursor.fetchone()[0]

            if employees_rows == 0:
                self.cursor.executemany("""
                    INSERT INTO empleados (tipo_empleado, nombres, apellidos, rnc, telefono, email, calle, sector, ciudad, codigo_postal, cargo, sucursal_asignada, turno, distribucion_semanal, hora_entrada, hora_salida, porcentaje_comision, cuenta_bancaria, clave_acceso, fecha_registro) 
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, empleados_data)

            self.cursor.execute("SELECT COUNT(*) FROM proveedores")
            suppliers_rows = self.cursor.fetchone()[0]

            if suppliers_rows == 0:
                self.cursor.executemany("""
                    INSERT INTO proveedores (tipo_proveedor, nombre, razon_social, rnc, telefono, email, direccion_fiscal, fecha_registro) 
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, proveedores_data)

            self.cursor.execute("SELECT COUNT(*) FROM productos")
            productos_rows = self.cursor.fetchone()[0]

            if productos_rows == 0:
                self.cursor.executemany("""
                    INSERT INTO productos (nombre, descripcion, categoria, marca, unidad_medida, precio_venta, precio_compra, descuento, impuesto, stock_actual, stock_minimo, stock_maximo, imagen, fecha_registro) 
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, productos_data)

            self.connection.commit()
            print("Database successfully populated")
            
        except sqlite3.Error as error:
            print("Error inserting data: ", error)
            
        finally:
            self.connection.close()