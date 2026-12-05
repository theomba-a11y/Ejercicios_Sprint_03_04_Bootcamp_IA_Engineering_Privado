# ================= CARRITO DE LA TIENDA =================
# Creo una lista vacia para guardar los productos del pedido.
carrito = []

# Añado dos productos al carrito con el metodo append.
carrito.append("Ordenador")
carrito.append("Teclado")
print("Productos del carrito:", carrito)

# Quito el teclado y compruebo lo que queda en el pedido.
carrito.remove("Teclado")
print("Carrito despues de quitar el teclado:", carrito)

# len me indica cuantos productos tengo en el carrito.
print("Total de productos:", len(carrito))
