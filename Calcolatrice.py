logo = """
_____________________                              _____________________
`-._:  .:'   `:::  .:\           |\__/|           /::  .:'   `:::  .:.-'
    \      :          \          |:   |          /         :       /    
     \     ::    .     `-_______/ ::   \_______-'   .      ::   . /      
      |  :   :: ::'  :   :: ::'  :   :: ::'      :: ::'  :   :: :|       
      |     ;::         ;::         ;::         ;::         ;::  |       
      |  .:'   `:::  .:'   `:::  .:'   `:::  .:'   `:::  .:'   `:|       
      /     :           :           :           :           :    \       
     /______::_____     ::    .     ::    .     ::   _____._::____\      
                   `----._:: ::'  :   :: ::'  _.----'                    
                          `--.       ;::  .--'                           
                              `-. .:'  .-'                               
                                 \    /                             
                                  \  /                                   
                                   \/ """
print (logo)
from utility_calc import *

def calcolatrice():
    print("Benvenuto nella Calcolatrice!")

    while True:
        print("\nMenu della Calcolatrice:")
        print("1. Addizione (+)")
        print("2. Sottrazione (-)")
        print("3. Moltiplicazione (*)")
        print("4. Divisione (/)")
        print("5. Elevamento a Potenza (^)")
        print("6. Radice Quadrata (√)")
        print("7. Minimo di tre numeri")
        print("8. Massimo di tre numeri")
        print("9. Esci")

        while True:
            scelta = input("Seleziona un'operazione (1-9): ")
            if scelta in [str(i) for i in range(1, 10)]:
                break
            else:
                print("Scelta non valida. Riprova.")

        if scelta == '1':
            a = float(input("Inserisci il primo numero: "))
            b = float(input("Inserisci il secondo numero: "))
            risultato = addizione(a, b)
            print(f"Risultato: {a} + {b} = {risultato}")

        elif scelta == '2':
            a = float(input("Inserisci il primo numero: "))
            b = float(input("Inserisci il secondo numero: "))
            risultato = sottrazione(a, b)
            print(f"Risultato: {a} - {b} = {risultato}")

        elif scelta == '3':
            a = float(input("Inserisci il primo numero: "))
            b = float(input("Inserisci il secondo numero: "))
            risultato = moltiplicazione(a, b)
            print(f"Risultato: {a} * {b} = {risultato}")

        elif scelta == '4':
            a = float(input("Inserisci il primo numero: "))
            b = float(input("Inserisci il secondo numero: "))
            try:
                risultato = divisione(a, b)
                print(f"Risultato: {a} / {b} = {risultato}")
            except ValueError as e:
                print(e)

        elif scelta == '5':
            a = float(input("Inserisci la base: "))
            b = float(input("Inserisci l'esponente: "))
            risultato = elevamento_a_potenza(a, b)
            print(f"Risultato: {a} ^ {b} = {risultato}")

        elif scelta == '6':
            a = float(input("Inserisci il numero: "))
            try:
                risultato = radice_quadrata(a)
                print(f"Risultato: √{a} = {risultato}")
            except ValueError as e:
                print(e)

        elif scelta == '7':
            a = float(input("Inserisci il primo numero: "))
            b = float(input("Inserisci il secondo numero: "))
            c = float(input("Inserisci il terzo numero: "))
            risultato = minimo(a, b, c)
            print(f"Il minimo tra {a}, {b} e {c} è: {risultato}")

        elif scelta == '8':
            a = float(input("Inserisci il primo numero: "))
            b = float(input("Inserisci il secondo numero: "))
            c = float(input("Inserisci il terzo numero: "))
            risultato = massimo(a, b, c)
            print(f"Il massimo tra {a}, {b} e {c} è: {risultato}")

        elif scelta == '9':
            print("Uscita dalla Calcolatrice...")
            break

        while True:
            continua = input("Vuoi effettuare un'altra operazione? (s/n): ")
            if continua.lower() == 's':
                break
            elif continua.lower() == 'n':
                print("Grazie per aver utilizzato la Calcolatrice. Arrivederci!")
                return
            else:
                print("Scelta non valida. Riprova.")

# Esegui la calcolatrice
calcolatrice()
