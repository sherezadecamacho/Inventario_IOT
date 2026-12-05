CREATE DATABASE IF NOT EXISTS mydb CHARACTER SET utf8mb4;
USE mydb;
CREATE TABLE rol (id_rol INT AUTO_INCREMENT PRIMARY KEY, nombre_rol VARCHAR(30) NOT NULL UNIQUE, descripcion VARCHAR(100));
CREATE TABLE usuario (id_usuario INT AUTO_INCREMENT PRIMARY KEY, nombre VARCHAR(80) NOT NULL, usuario VARCHAR(20) NOT NULL UNIQUE,
  contrasena VARCHAR(100) NOT NULL, id_rol INT NOT NULL, FOREIGN KEY (id_rol) REFERENCES rol(id_rol));
CREATE TABLE proveedor (id_proveedor INT AUTO_INCREMENT PRIMARY KEY, nombre VARCHAR(80) NOT NULL, telefono VARCHAR(20), correo VARCHAR(80), direccion VARCHAR(120));
CREATE TABLE insumo (id_insumo INT AUTO_INCREMENT PRIMARY KEY, nombre VARCHAR(80) NOT NULL, cantidad INT NOT NULL DEFAULT 0,
  unidad_medida VARCHAR(20) NOT NULL, stock_minimo INT NOT NULL DEFAULT 0, precio DECIMAL(10,2) NOT NULL, fecha_vencimiento DATE NULL,
  imagen VARCHAR(255) NULL, id_proveedor INT NULL, FOREIGN KEY (id_proveedor) REFERENCES proveedor(id_proveedor));
CREATE TABLE movimiento (id_movimiento INT AUTO_INCREMENT PRIMARY KEY, fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  tipo_movimiento ENUM('Entrada','Salida') NOT NULL, cantidad INT NOT NULL, id_insumo INT NOT NULL, id_usuario INT NOT NULL,
  FOREIGN KEY (id_insumo) REFERENCES insumo(id_insumo), FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario));
