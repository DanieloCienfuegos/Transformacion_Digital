def calcular_promedio(numeros: list[float]) -> float:
    """
    Calcula la media aritmética de una lista de valores numéricos.

    Args:
        numeros (list[float]): Lista de números enteros o decimales.

    Returns:
        float: El promedio de los números ingresados.

    Raises:
        ValueError: Si la lista proporcionada está vacía.
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía para calcular el promedio.")
    
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    calificaciones = [8.5, 9.0, 10.0, 7.5]
    print(f"Promedio: {calcular_promedio(calificaciones)}")