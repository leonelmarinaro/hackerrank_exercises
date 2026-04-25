"""
Debemos identificar cuantas letras "a" hay en una secuencia de caracteres "s"
repetida una "n" cantidad de caracteres de ese cadena infinita definida por repeticiones del
substring s

Vamos a contar la cantidad de letras 'a' que hay en el patron
Luego vamos a identificar cuantas veces entra el patron en el largo objetivo 'n'
Luego vamos a ver cuantas 'a' hay en el sobrante del substring y sumarlas al acumulado
"""


def repeated_string(s: str, n: int) -> int:
    # 'a' por ciclo completo × ciclos + 'a' en el resto
    a_por_ciclo = s.count("a")
    ciclos_completos = n // len(s)
    resto = n % len(s)

    return (a_por_ciclo * ciclos_completos) + s[:resto].count("a")


if __name__ == "__main__":
    s = "aba"
    n = 10
    expected = 7
    assert repeated_string(s, n) == 7
