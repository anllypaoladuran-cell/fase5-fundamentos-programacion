# ==============================================================================
# UNAD - Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Curso: Fundamentos de Programación (Código: 213022) | Grupo: 213022_206
# Fase 5 - Evaluación Final POA
# Problema 2: Promoción de menú de restaurante
# Estudiante: [Anlly Paola Duran Perez]
# ==============================================================================

# Matriz bidimensional del menú: [Nombre del producto, Categoría, Precio base]
MENU_RESTAURANTE = [
    ["Hamburguesa Gourmet", "Platos Fuertes", 25000],
    ["Perro Caliente Especial", "Platos Fuertes", 18000],
    ["Pizza Artesanal", "Platos Fuertes", 32000],
    ["Ensalada César", "Entradas", 15000],
    ["Jugo Natural de Lulo", "Bebidas", 7000],
    ["Cheesecake de Frutos Rojos", "Postres", 14000]
]

# Constantes de configuración de la regla de negocio
CATEGORIA_OBJETIVO = "Platos Fuertes"
UMBRAL_PRECIO = 20000
PORCENTAJE_DESCUENTO = 0.15


def calcular_precio_final(categoria: str, precio_base: float, categoria_promocion: str, umbral: float) -> float:
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral.

    Parámetros:
        categoria (str): Categoría actual del producto.
        precio_base (float): Precio base original del producto.
        categoria_promocion (str): Categoría seleccionada para la oferta.
        umbral (float): Precio mínimo para habilitar el descuento.

    Retorna:
        float: Precio final con descuento si aplica; de lo contrario, precio base.
    """
    if categoria == categoria_promocion and precio_base > umbral:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        return precio_base - descuento
    else:
        return precio_base


def generar_informe_menu(matriz_menu: list) -> None:
    """
    Recorre la matriz del menú, evalúa la regla de promoción
    y muestra el informe tabulado en la consola.

    Parámetros:
        matriz_menu (list): Matriz bidimensional con los datos del catálogo.
    """
    print("\n========================================================================")
    print("           RESTAURANTE EL BUEN SABOR - INFORME DE PROMOCIONES          ")
    print("========================================================================")
    print(f"Promoción activa: {PORCENTAJE_DESCUENTO * 100:.0f}% de descuento en '{CATEGORIA_OBJETIVO}' con precio > ${UMBRAL_PRECIO:,.0f}\n")
    print(f"{'Producto':<28} | {'Categoría':<15} | {'P. Base':<10} | {'P. Final':<10} | {'Estado'}")
    print("-" * 80)

    for producto in matriz_menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)

        if precio_final < precio_base:
            estado = "¡Descuento 15%!"
        else:
            estado = "Sin Descuento"

        print(f"{nombre:<28} | {categoria:<15} | ${precio_base:<9,.0f} | ${precio_final:<9,.0f} | {estado}")

    print("========================================================================\n")


if __name__ == "__main__":
    generar_informe_menu(MENU_RESTAURANTE)