from conexion import CConexion

class UsuariosDAO:
    @staticmethod
    def crear(n, e):
        db = CConexion.ConexionBaseDeDatos()
        if db:
            cursor = db.cursor()
            cursor.execute("INSERT INTO usuarios (nombre, email) VALUES (%s, %s)", (n, e))
            db.commit()
            db.close()
            print("✅ Guardado.")

    @staticmethod
    def listar():
        db = CConexion.ConexionBaseDeDatos()
        if db:
            cursor = db.cursor()
            cursor.execute("SELECT * FROM usuarios")
            res = cursor.fetchall()
            db.close()
            return res
    @staticmethod
    def actualizar(id_u, n, e):
        db = CConexion.ConexionBaseDeDatos()
        if db:
            cursor = db.cursor()
            sql = "UPDATE usuarios SET nombre = %s, email = %s WHERE id = %s"
            cursor.execute(sql, (n, e, id_u))
            db.commit()
            db.close()
            print("🔄 Usuario actualizado.")

    @staticmethod
    def eliminar(id_u):
        db = CConexion.ConexionBaseDeDatos()
        if db:
            cursor = db.cursor()
            sql = "DELETE FROM usuarios WHERE id = %s"
            cursor.execute(sql, (id_u,))
            db.commit()
            db.close()
            print("❌ Usuario eliminado.")