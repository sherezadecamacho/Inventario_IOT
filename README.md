# GestioWeb (Flask + MySQL, red local)
1. Instalar Python 3.10+ y MySQL 8. `pip install -r requirements.txt`
2. Copiar `.env.example` a `.env` y poner tus claves (exportarlas como variables de entorno).
3. Cargar `database/esquema.sql` y luego `database/datos_prueba.sql` en MySQL Workbench.
4. `python seed.py` (crea admin/admin123 y encargado/enc123 con bcrypt).
5. `python app.py` y abrir `http://IP_DEL_EQUIPO:8080` desde cualquier equipo de la LAN.
