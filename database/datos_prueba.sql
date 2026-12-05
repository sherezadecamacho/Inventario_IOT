USE mydb;
INSERT INTO rol (nombre_rol, descripcion) VALUES ('Administrador','Acceso total'),('Encargado','Inventario y movimientos');

-- Proveedores/marcas del portafolio de IoT Agile (datos de contacto ficticios para pruebas)
INSERT INTO proveedor (nombre, telefono, correo, direccion) VALUES
 ('Teltonika Networks','3001000001','ventas@teltonika.example','Bogotá, Colombia'),
 ('Advantech','3001000002','ventas@advantech.example','Bogotá, Colombia'),
 ('Ecowitt','3001000003','ventas@ecowitt.example','Medellín, Colombia'),
 ('ZKTeco','3001000004','ventas@zkteco.example','Bucaramanga, Colombia'),
 ('Bolide Technology','3001000005','ventas@bolide.example','Cali, Colombia'),
 ('Raspberry Pi (distribuidor)','3001000006','ventas@rpi-dist.example','Bogotá, Colombia'),
 ('CertiProf','3001000007','vouchers@certiprof.example','Virtual');

-- Precios en COP, aproximados y solo para pruebas.
-- Incluye casos para probar estados: Stock bajo, Agotado, Próximo a vencer y Vencido.
INSERT INTO insumo (nombre, cantidad, unidad_medida, stock_minimo, precio, fecha_vencimiento, id_proveedor) VALUES
 ('Raspberry Pi 5 - 8 GB RAM',12,'unidad',5,650000,NULL,6),
 ('Router LTE RUT200 Teltonika',8,'unidad',4,480000,NULL,1),
 ('Cámara solar 4G BN7036-4GS',3,'unidad',4,890000,NULL,5),
 ('Terminal biométrico MULTIBIO-800-V2',0,'unidad',2,1250000,NULL,4),
 ('Estación meteorológica WS3900',6,'unidad',2,780000,NULL,3),
 ('Concentrador Wi-Fi IoT GW3001',10,'unidad',3,350000,NULL,3),
 ('Cámara AI industrial ICAM-540',2,'unidad',1,5200000,NULL,2),
 ('Kit desarrollo IA MIC-710AIL-DVA',4,'unidad',2,2900000,NULL,2),
 ('Voucher examen Scrum Master',15,'unidad',5,420000,'2026-12-20',7),
 ('Voucher examen ISO 27000',2,'unidad',2,450000,'2026-11-15',7),
 ('Tarjeta microSD 64 GB',25,'unidad',10,38000,NULL,NULL),
 ('Cable UTP Cat6 (rollo 305 m)',3,'rollo',2,420000,NULL,NULL);
