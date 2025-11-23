
def es_amagrama(palabra1: str, palabra2: str) -> bool:
    # Si son exactamente iguales, no son anagramas
    if palabra1 == palabra2:
        return False
    
    # Compara los caracteres ordenados
    return sorted(palabra1.lower()) == sorted(palabra2.lower())


a = "amor"
b = "roma"
resultado = es_amagrama(a, b)

print(f"¿{a} y {b} son anagramas? {resultado}")


