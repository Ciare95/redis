import redis

class ProductoCRUD:
    def __init__(self):
        try:
            self.r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
            self.r.ping()
            print("Conectado exitosamente a Redis")
        except redis.ConnectionError:
            print("Error: No se pudo conectar a Redis")
            exit(1)
    
    def crear_producto(self, id_producto, nombre, precio, categoria):
        """Crear un nuevo producto"""
        producto_data = {
            "nombre": nombre,
            "precio": str(precio),
            "categoria": categoria
        }
        self.r.hset(f"producto:{id_producto}", mapping=producto_data)
        print(f"Producto {id_producto} creado exitosamente")
    
    def leer_producto(self, id_producto):
        """Leer un producto por ID"""
        producto = self.r.hgetall(f"producto:{id_producto}")
        if producto:
            print(f"Producto {id_producto}:")
            for campo, valor in producto.items():
                print(f"  {campo}: {valor}")
        else:
            print(f"Producto {id_producto} no encontrado")
        return producto
    
    def actualizar_producto(self, id_producto, campo, nuevo_valor):
        """Actualizar un campo específico de un producto"""
        if self.r.exists(f"producto:{id_producto}"):
            self.r.hset(f"producto:{id_producto}", campo, nuevo_valor)
            print(f"Campo '{campo}' del producto {id_producto} actualizado a '{nuevo_valor}'")
        else:
            print(f"Producto {id_producto} no encontrado")
    
    def eliminar_producto(self, id_producto):
        """Eliminar un producto"""
        if self.r.exists(f"producto:{id_producto}"):
            self.r.delete(f"producto:{id_producto}")
            print(f"Producto {id_producto} eliminado exitosamente")
        else:
            print(f"Producto {id_producto} no encontrado")
    
    def listar_productos(self):
        """Listar todos los productos"""
        print("Lista de productos:")
        print("=" * 40)
        keys = self.r.keys("producto:*")
        if not keys:
            print("No hay productos registrados")
            return
        
        for key in keys:
            id_producto = key.split(":")[1]
            producto = self.r.hgetall(key)
            print(f"ID: {id_producto}")
            for campo, valor in producto.items():
                print(f"  {campo}: {valor}")
            print("-" * 20)

def main():
    crud = ProductoCRUD()
    
    # Demostracion del CRUD
    print("\n=== DEMOSTRACION DEL SISTEMA CRUD PARA PRODUCTOS ===")
    
    # Crear productos
    print("\n1. Creando productos...")
    crud.crear_producto("001", "Laptop", 1500.00, "Electronica")
    crud.crear_producto("002", "Mouse", 25.50, "Accesorios")
    crud.crear_producto("003", "Teclado", 45.00, "Accesorios")
    
    # Listar productos
    print("\n2. Listando todos los productos...")
    crud.listar_productos()
    
    # Leer producto específico
    print("\n3. Leyendo producto especifico...")
    crud.leer_producto("001")
    
    # Actualizar producto
    print("\n4. Actualizando producto...")
    crud.actualizar_producto("002", "precio", "30.00")
    
    # Verificar actualizacion
    print("\n5. Verificando actualizacion...")
    crud.leer_producto("002")
    
    # Eliminar producto
    print("\n6. Eliminando producto...")
    crud.eliminar_producto("003")
    
    # Listar productos finales
    print("\n7. Lista final de productos...")
    crud.listar_productos()

if __name__ == "__main__":
    main()
