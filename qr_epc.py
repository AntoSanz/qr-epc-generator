#!/usr/bin/env python3
"""Genera un QR EPC (SEPA Credit Transfer) en local, sin enviar datos a ninguna web.

Uso:
    pip install segno
    python qr_epc.py

Edita las 3 variables de la sección CONFIGURACIÓN y ejecuta.
"""
import segno

# ---------- CONFIGURACIÓN ----------
NOMBRE = "NOMBRE Y APELLIDOS"            # titular de la cuenta (máx. 70 caracteres)
IBAN = "ES00 0000 0000 0000 0000 0000"  #  IBAN
CONCEPTO = "CONCEPTO"               # máx. 140 caracteres
# -----------------------------------


def iban_valido(iban: str) -> bool:
    """Comprueba los dígitos de control del IBAN (módulo 97)."""
    iban = iban.replace(" ", "").upper()
    if len(iban) < 15 or not iban.isalnum():
        return False
    reordenado = iban[4:] + iban[:4]
    numero = "".join(str(int(c, 36)) for c in reordenado)
    return int(numero) % 97 == 1


def payload_epc(nombre: str, iban: str, concepto: str) -> str:
    # 11 líneas fijas, en este orden (guía EPC069-12, versión 002)
    lineas = [
        "BCD",                  # etiqueta de servicio
        "002",                  # versión
        "1",                    # codificación: UTF-8
        "SCT",                  # SEPA Credit Transfer
        "",                     # BIC (opcional en v002)
        nombre,                 # beneficiario
        iban.replace(" ", ""),  # IBAN sin espacios
        "",                     # importe vacío: lo escribe el invitado
        "",                     # propósito (opcional)
        "",                     # referencia estructurada (vacía; usamos texto)
        concepto,               # concepto libre
    ]
    return "\n".join(lineas)


if __name__ == "__main__":
    if not iban_valido(IBAN):
        raise SystemExit("IBAN no válido: revisa los dígitos.")

    datos = payload_epc(NOMBRE, IBAN, CONCEPTO)
    # EPC exige corrección de errores nivel M
    qr = segno.make(datos, error="m", micro=False, encoding="utf-8")

    qr.save("qr_epc_iban.svg", scale=10, border=4)   # vectorial: ideal para imprenta
    qr.save("qr_epc_iban.png", scale=20, border=4)   # alta resolución
    print("Listo: qr_epc_iban.svg y qr_epc_iban.png")
