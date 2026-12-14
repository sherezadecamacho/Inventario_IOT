# GestioWeb

Aplicación web local para el control de inventarios y la gestión de proveedores de MiPyMEs comerciales. Se ejecuta en un equipo de la red local (LAN) del comercio y se usa desde el navegador. Proyecto productivo del programa Programación de Software (SENA, ficha 3336034). Datos de prueba basados en la empresa IoT Agile.

## Tecnologías

- Python 3.10 o superior y Flask
- MySQL Server 8.x (base de datos `mydb`)
- HTML, Jinja2 y Bootstrap 5
- bcrypt para el cifrado de contraseñas

## Funcionalidades del PMV

- Inicio de sesión con roles (Administrador y Encargado) y contraseñas cifradas con bcrypt
- Inventario de insumos: crear, consultar, editar y eliminar (eliminar solo el Administrador)
- Entradas y salidas de mercancía con actualización automática del stock e historial por fechas
- Alertas de stock bajo, agotado, próximo a vencer y vencido
- Directorio de proveedores, también desde el formulario de insumo con la opción "Otros"
- Gestión de usuarios (Administrador) y reporte de productos agotados

## Estructura del proyecto

```
Inventario_IOT/
├── app.py              Rutas, sesiones y control de acceso por rol
├── seed.py             Crea los usuarios iniciales
├── requirements.txt    Dependencias
├── .env.example        Nombres de las variables de entorno (valores de ejemplo)
├── app/
│   ├── conexion/       ConexionBD (patrón Singleton)
│   ├── dao/            Acceso a datos (consultas SQL)
│   └── servicio/       Lógica de negocio y validaciones
├── database/           esquema.sql, datos_prueba.sql y modelo físico
├── static/             Estilos de Bootstrap servidos localmente
└── templates/          Vistas HTML
```

## Instalación y ejecución (Windows)

1. Instalar Python 3.10 o superior y MySQL Server 8.x.
2. Descargar el proyecto y abrir una terminal PowerShell dentro de la carpeta.
3. Instalar las dependencias:
   ```
   pip install -r requirements.txt
   ```
4. En MySQL Workbench, ejecutar en este orden:
   1. `database/esquema.sql`
   2. `database/datos_prueba.sql`
5. Definir las variables de entorno en la misma terminal (la aplicación no lee el archivo `.env`; `.env.example` solo muestra los nombres de las variables):
   ```
   $env:DB_PASSWORD="su_clave_de_mysql"
   $env:SECRET_KEY="una_frase_larga_y_secreta"
   ```
   Opcionalmente: `DB_HOST` (por defecto `localhost`), `DB_USER` (por defecto `root`) y `DB_NAME` (por defecto `mydb`).
6. Crear los usuarios iniciales:
   ```
   python seed.py
   ```
7. Iniciar la aplicación:
   ```
   python app.py
   ```
8. Abrir `http://localhost:8081` en el navegador.

Las variables de entorno solo duran mientras la terminal esté abierta; hay que definirlas de nuevo en cada sesión.

## Usuarios de prueba

| Identificación | Contraseña | Rol |
|---|---|---|
| admin | admin123 | Administrador |
| encargado | enc123 | Encargado |

Son credenciales solo para pruebas. Cámbielas antes de usar el sistema en un comercio real.

## Acceso desde otros equipos de la red local

La aplicación escucha en todas las interfaces (puerto 8081). Desde otro equipo de la misma red se abre `http://IP_DEL_SERVIDOR:8081`. Puede ser necesario permitir el puerto 8081 en el firewall de Windows.

## Base de datos

El script `database/esquema.sql` crea la base `mydb` con cinco tablas: `rol`, `usuario`, `proveedor`, `insumo` y `movimiento`. El script `database/datos_prueba.sql` carga roles, proveedores e insumos de prueba. El diagrama entidad-relación físico está en `database/Modelo Fisico.png`.

## Seguridad

- Las contraseñas se almacenan con hash bcrypt, nunca en texto plano.
- Las consultas SQL usan parámetros para evitar la inyección SQL.
- No se suben credenciales reales al repositorio.

## Estado del proyecto y pendientes

Este es el avance de la segunda entrega del PMV. Pendiente para la entrega final:

- Detalle del insumo con foto y carga de imágenes
- Edición de usuarios (nombre y rol)
- Pruebas en red con varios equipos y respaldos con `mysqldump`

## Autora

Sherezade Camacho de Rubiano, SENA, Centro de Comercio y Servicios, Bucaramanga.
