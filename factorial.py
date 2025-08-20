def factorial(n):
    """
    Calcula el factorial de un número entero no negativo.
    
    Args:
        n (int): Número entero no negativo
        
    Returns:
        int: El factorial de n
        
    Raises:
        ValueError: Si n es negativo
        TypeError: Si n no es un entero
    """
    # Validación de entrada
    if not isinstance(n, int):
        raise TypeError("El argumento debe ser un entero")
    
    if n < 0:
        raise ValueError("No se puede calcular factorial de un número negativo")
    
    # Casos base
    if n == 0 or n == 1:
        print("Caso base: factorial({}) = 1".format(n))
        return 1
    
    # Caso recursivo
    print("Calculando factorial({}) = {} * factorial({})".format(n, n, n-1))
    result = n * factorial(n - 1)
    print("factorial({}) = {}".format(n, result))
    return result


def main():
    """Función principal para ejecutar el programa"""
    try:
        # Solicitar entrada al usuario
        n = int(input("Ingrese un número entero no negativo: "))
        
        # Calcular y mostrar el resultado
        resultado = factorial(n)
        print("\nEl factorial de {} es: {}".format(n, resultado))
        
    except ValueError as e:
        print("Error: {}".format(e))
    except TypeError as e:
        print("Error: {}".format(e))
    except KeyboardInterrupt:
        print("\nPrograma interrumpido por el usuario")
    except Exception as e:
        print("Error inesperado: {}".format(e))


if __name__ == "__main__":
    main()