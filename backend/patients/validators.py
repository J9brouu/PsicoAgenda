
import re
from django.core.exceptions import ValidationError

def validate_chilean_rut(value):
    rut = value.replace(".", "").replace("-", "").upper()

    if not re.fullmatch(r"\d{7,8}[0-9K]", rut):
        raise ValidationError("El formato del RUT no es válido.")

    number = rut[:-1]
    verifier = rut[-1]

    reversed_digits = map(int, reversed(number))

    total = 0
    multiplier = 2

    for digit in reversed_digits:
        total += digit * multiplier
        multiplier = 2 if multiplier == 7 else multiplier + 1

    result = 11 - (total % 11)

    if result == 11:
        expected = "0"
    elif result == 10:
        expected = "K"
    else:
        expected = str(result)

    if verifier != expected:
        raise ValidationError("El dígito verificador del RUT es incorrecto.")
