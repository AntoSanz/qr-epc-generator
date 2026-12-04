#!/usr/bin/env python3
"""Genera un QR que contiene solo el IBAN en texto.
Al escanearlo con la cámara del móvil, aparece el IBAN y el botón "Copiar".

Uso:
    pip install segno
    python qr_iban.py
"""
import segno

# ---------- CONFIGURACIÓN ----------
IBAN = "ES5015830001149104781183"  #  IBAN
# -----------------------------------


def iban_valido(iban: str) -> bool:
    """Comprueba los dígitos de control del IBAN (módulo 97)."""
    iban = iban.replace(" ", "").upper()
    if len(iban) < 15 or not iban.isalnum():
        return False
    reordenado = iban[4:] + iban[:4]
    numero = "".join(str(int(c, 36)) for c in reordenado)
    return int(numero) % 97 == 1


if __name__ == "__main__":
    if not iban_valido(IBAN):
        raise SystemExit("IBAN no válido: revisa los dígitos.")

    qr = segno.make(IBAN.replace(" ", "").upper(), error="m")
    qr.save("qr_iban.svg", scale=10, border=4)   # vectorial: ideal para imprenta
    qr.save("qr_iban.png", scale=20, border=4)   # alta resolución
    print("Listo: qr_iban.svg y qr_iban.png")
