def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Módulo para determinar la cantidad exacta a pedir para un artículo.
    
    Args:
        stock_actual (int): Stock actual del artículo
        stock_minimo (int): Stock mínimo requerido
    
    Returns:
        int: Cantidad a pedir (0 si no necesita reabastecimiento)
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0

def auditar_inventario():
    """
    Función principal que audita el inventario y genera la lista de pedidos.
    """
    # Matriz con al menos 5 artículos: [Código, Nombre, Stock Actual, Stock Mínimo]
    inventario = [
        ["ART001", "Laptop Dell XPS", 5, 10],
        ["ART002", "Mouse Logitech", 25, 20],
        ["ART003", "Teclado Mecánico", 8, 15],
        ["ART004", "Monitor 24\"", 12, 12],
        ["ART005", "Cable HDMI", 3, 5],
        ["ART006", "Impresora HP", 2, 4]
    ]
    
    print("=== AUDITORÍA DE INVENTARIO ===")
    print("Código\tNombre Artículo\t\tStock Actual\tMínimo\tCantidad a Pedir")
    print("-" * 70)
    
    pedidos = []
    
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        
        # Solo agregar a pedidos si necesita reabastecimiento
        if cantidad_pedir > 0:
            pedidos.append((nombre, cantidad_pedir))
        
        # Mostrar toda la información del inventario
        print(f"{codigo}\t{nombre:<20}\t{stock_actual:<12}\t{stock_minimo:<6}\t{cantidad_pedir}")
    
    print("-" * 70)
    
    # Mostrar lista de pedidos
    print("\n=== LISTA DE PEDIDOS ===")
    if pedidos:
        total_articulos = len(pedidos)
        total_unidades = sum(cantidad for _, cantidad in pedidos)
        
        print(f"Se necesitan reabastecer {total_articulos} artículos:")
        print("Artículo\t\tCantidad")
        print("-" * 35)
        
        for nombre, cantidad in pedidos:
            print(f"{nombre:<20}\t{cantidad}")
        
        print("-" * 35)
        print(f"TOTAL UNIDADES A PEDIR: {total_unidades}")
    else:
        print("¡No se requieren pedidos! Todo el inventario está completo.")

# Ejecutar la auditoría
if __name__ == "__main__":
    auditar_inventario()