from modelo.conexion import ConexionDB

CATEGORIAS = ["Ramo", "Planta", "Centro de mesa", "Flor suelta", "Complemento"]


class Producto:
    def __init__(self, id_producto=None, titulo="", categoria="", precio=0.0,
                 contenido="", imagen=None):
        self.id_producto = id_producto
        self.titulo = titulo
        self.categoria = categoria
        self.precio = precio
        self.contenido = contenido
        self.imagen = imagen

    @staticmethod
    def _desde_fila(fila):
        return Producto(fila["id_producto"], fila["titulo"], fila["categoria"],
                        float(fila["precio"]), fila["contenido"], fila["imagen"])

    @staticmethod
    def listar(texto=""):
        """Devuelve todos los productos, o los que contengan `texto` en título o categoría."""
        productos = []
        conexion = ConexionDB.conectar()
        if conexion is None:
            return productos
        cursor = conexion.cursor(dictionary=True)
        try:
            patron = f"%{texto.strip()}%"
            cursor.execute(
                """SELECT * FROM producto
                   WHERE titulo LIKE %s OR categoria LIKE %s
                   ORDER BY titulo""",
                (patron, patron),
            )
            productos = [Producto._desde_fila(f) for f in cursor.fetchall()]
        finally:
            cursor.close()
            conexion.close()
        return productos

    @staticmethod
    def seleccionarById(id_producto):
        conexion = ConexionDB.conectar()
        if conexion is None:
            return None
        cursor = conexion.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM producto WHERE id_producto = %s", (id_producto,))
            fila = cursor.fetchone()
            return Producto._desde_fila(fila) if fila else None
        finally:
            cursor.close()
            conexion.close()

    @staticmethod
    def insertar(p):
        return Producto._ejecutar(
            """INSERT INTO producto (titulo, categoria, precio, contenido, imagen)
               VALUES (%s, %s, %s, %s, %s)""",
            (p.titulo, p.categoria, p.precio, p.contenido, p.imagen),
        )

    @staticmethod
    def modificar(p):
        return Producto._ejecutar(
            """UPDATE producto
               SET titulo = %s, categoria = %s, precio = %s, contenido = %s, imagen = %s
               WHERE id_producto = %s""",
            (p.titulo, p.categoria, p.precio, p.contenido, p.imagen, p.id_producto),
        )

    @staticmethod
    def borrar(id_producto):
        return Producto._ejecutar("DELETE FROM producto WHERE id_producto = %s", (id_producto,))

    @staticmethod
    def _ejecutar(consulta, valores):
        conexion = ConexionDB.conectar()
        if conexion is None:
            return False
        cursor = conexion.cursor()
        try:
            cursor.execute(consulta, valores)
            conexion.commit()
            return cursor.rowcount >= 1
        except Exception:
            conexion.rollback()
            raise
        finally:
            cursor.close()
            conexion.close()
