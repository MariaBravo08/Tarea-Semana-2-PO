class Prenda:
    def __init__(self, nombre, talla, precio, cantidad):
        self.nombre = nombre
        self.talla = talla
        self.precio = precio
        self.cantidad = cantidad

    def mostrar_info(self):
        print("Producto:", self.nombre)
        print("Talla:", self.talla, "| Precio: $" + str(round(self.precio, 2)))
        print("Stock disponible:", self.cantidad)
        print("-" * 30)

    def aplicar_descuento(self, descuento):
        if descuento > 0 and descuento < 100:
            rebaja = self.precio * (descuento / 100)
            self.precio = self.precio - rebaja
            print("Se aplico un", descuento, "% de descuento a", self.nombre)
        else:
            print("Descuento no valido")


# Crear dos prendas distintas
p1 = Prenda("Blusa manga corta", "M", 22.5, 6)
p2 = Prenda("Pantalon jean recto", "L", 35.0, 4)

# Probar metodos
p1.mostrar_info()
p2.mostrar_info()

p1.aplicar_descuento(10)
p2.aplicar_descuento(15)

print("\nPrecios despues del descuento:")
p1.mostrar_info()
p2.mostrar_info()