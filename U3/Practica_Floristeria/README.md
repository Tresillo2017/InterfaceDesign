# Floristería "La alegría de la huerta"
1. Arrancar MySQL/MariaDB (XAMPP) e importar `floristeria.sql` (phpMyAdmin o `mysql -u root < floristeria.sql`).
2. Ajustar usuario/contraseña en `modelo/conexion.py` si hace falta.
3. `uv sync` y `uv run main.py`.
4. Si se edita un `.ui`: `uv run pyside6-uic interfaces/X.ui -o vista/X_ui.py`.
