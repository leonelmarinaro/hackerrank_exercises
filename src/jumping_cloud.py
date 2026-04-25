def jumpingOnClouds(clouds: list[int]) -> int:
    saltos = 0
    n = len(clouds)
    i = 0

    # Verificar si tengo 1 lugar más para saltar
    while i < n - 1:
        # Verificar doble salto, si hay 2 lugares y si ese lugar es 0
        # Es importante utilizar 'and' y no '&' porque asi es lazy y no eager
        if i + 2 < n and clouds[i + 2] == 0:
            # entonces salto 2 lugares
            i += 2
        else:
            # entonces salto 1 lugares
            i += 1

        # Siempre el salto es 1
        saltos += 1

    return saltos


if __name__ == "__main__":
    jumpingOnClouds([0, 0, 1, 0, 0, 1, 0])  # 7
