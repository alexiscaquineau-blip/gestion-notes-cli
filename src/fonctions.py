def moyenne(notes):
    if not notes:
        return 0.0
    return sum(notes) / len(notes)

def note_max(notes):
    return max(notes) if notes else None

def note_min(notes):
    return min(notes) if notes else None

def mention(moy):
    if moy >= 16:
        return "Très bien"
    if moy >= 14:
        return "Bien"
    if moy >= 12:
        return "Assez bien"
    if moy >= 10:
        return "Passable"
    return "Insuffisant"