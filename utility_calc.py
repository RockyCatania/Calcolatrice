# calcolatrice.py
import math

def addizione(a, b):
    return a + b

def sottrazione(a, b):
    return a - b

def moltiplicazione(a, b):
    return a * b

def divisione(a, b):
    if b == 0:
        raise ValueError("Errore: Divisione per zero.")
    return a / b

def elevamento_a_potenza(base, esponente):
    return base ** esponente

def radice_quadrata(numero):
    if numero < 0:
        raise ValueError("Errore: Impossibile calcolare la radice quadrata di un numero negativo.")
    return math.sqrt(numero)

def minimo(a, b, c):
    return min(a, b, c)

def massimo(a, b, c):
    return max(a, b, c)
