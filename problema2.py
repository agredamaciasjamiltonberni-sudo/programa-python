# ============================================================
# Curso: Fundamentos de Programación - Código: 213022
# UNAD - Fase 5 - Evaluación Final POA
# Problema 2: Gestión de precios del menú de restaurante
# Estudiante: JAMILTON BERNI AGREDA MACIAS
# ============================================================

# Función (módulo) para calcular el precio final de un producto
def calcular_precio_final(nombre, categoria, precio_base, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando la promoción si corresponde.

    Parámetros:
        nombre (str): Nombre del producto.
        categoria (str): Categoría del producto.
        precio_base (float): Precio base del producto.
        categoria_objetivo (str): Categoría que aplica para el descuento.
        umbral_precio (float): Precio mínimo para aplicar el descuento.

    Retorna:
        float: Precio final con o sin descuento aplicado.
    """
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - 0.15)  # 15% de descuento
    else:
        precio_final = precio_base
    return precio_final


# ============================================================
# Programa principal
# ============================================================

def main():
    # Datos iniciales: matriz con 6 productos [Nombre, Categoría, Precio Base]
    menu = [
        ["Bandeja Paisa",     "Plato Fuerte",  28500.0],
        ["Sancocho de Gallina","Plato Fuerte",  22000.0],
        ["Limonada de Coco",  "Bebida",         8500.0],
        ["Jugo de Maracuyá",  "Bebida",         6000.0],
        ["Ensalada Mixta",    "Entrada",        12000.0],
        ["Patacones con Hogao","Entrada",        9500.0],
    ]

    # Parámetros de la promoción
    categoria_objetivo = "Plato Fuerte"
    umbral_precio = 20000.0

    # Encabezado del informe
    print("=" * 65)
    print("     RESTAURANTE - INFORME DE PRECIOS CON PROMOCIÓN APLICADA")
    print("=" * 65)
    print(f"  Categoría en promoción : {categoria_objetivo}")
    print(f"  Umbral de precio       : ${umbral_precio:,.0f}")
    print(f"  Descuento aplicado     : 15%")
    print("=" * 65)
    print(f"{'Producto':<25} {'Categoría':<15} {'Precio Base':>12} {'Precio Final':>12}")
    print("-" * 65)

    # Recorrer la matriz y calcular precios
    for fila in menu:
        nombre   = fila[0]
        categoria = fila[1]
        precio_base = fila[2]

        precio_final = calcular_precio_final(
            nombre, categoria, precio_base, categoria_objetivo, umbral_precio
        )

        # Indicar si se aplicó descuento
        descuento_aplicado = " (*)" if precio_final < precio_base else ""

        print(f"{nombre:<25} {categoria:<15} ${precio_base:>10,.0f} ${precio_final:>10,.0f}{descuento_aplicado}")

    print("-" * 65)
    print("  (*) Descuento del 15% aplicado")
    print("=" * 65)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
