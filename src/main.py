from fonctions import mention, moyenne, note_max, note_min

def lire_notes():
    notes = []
    while True:
        saisie = input("Note sur 20 (Entrée pour terminer) : ").strip().replace(",", ".")
        if saisie == "":
            break
        try:
            val = float(saisie)
        except ValueError:
            print("Entrée invalide.")
            continue
        if not (0.0 <= val <= 20.0):
            print("La note doit être entre 0 et 20.")
            continue
        notes.append(val)
    return notes

def main():
    notes = lire_notes()
    if not notes:
        print("Aucune note saisie.")
        return
    moy = moyenne(notes)
    print(f"Nombre de notes : {len(notes)}")
    print(f"Moyenne : {moy:.2f}/20 ({mention(moy)})")
    print(f"Meilleure note : {note_max(notes):.2f}")
    print(f"Moins bonne note : {note_min(notes):.2f}")

if __name__ == "__main__":
    main()