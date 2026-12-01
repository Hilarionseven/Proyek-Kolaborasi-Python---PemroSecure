def hitung(angka1, operator, angka2):

    if operator == "+":
        return angka1 + angka2

    elif operator == "-":
        return angka1 - angka2

    elif operator == "*":
        return angka1 * angka2

    elif operator == "/":
        if angka2 == 0:
            return "Tidak bisa dibagi 0"
        return angka1 / angka2

    else:
        return "Operator tidak valid"
