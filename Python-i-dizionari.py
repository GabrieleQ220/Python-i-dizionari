# Crea un dizioanrio che rappresenta uno studente con le seguenti chiavi:
# "nome","età" e "corso". Poi:
# - Modifica il valore di "età"
# - Aggiungi una nuova chiave "matricola"
# - Usa get() per recuperare un valore sconosciuto senza errore.
# - Itera su tutte le coppie chiave-valore e stampale 

studente = {"Nome": "Marco" , "Età": 30, "Corso": "Informatica"}
studente ["Età"] = 35
studente ["Matricola"] = 2289

studente.get("cognome") 
print (studente.get("cognome"))

for chiave, valore in studente.items():
    print(chiave, valore)
