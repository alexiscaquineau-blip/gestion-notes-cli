from fonctions import mention, moyenne, note_max, note_min

def run_tests():
    assert moyenne([]) == 0.0
    assert moyenne([10.0, 15.5]) == 12.75
    assert note_max([]) is None
    assert note_min([]) is None
    assert note_max([4.0, 19.5, 12.0]) == 19.5
    assert note_min([4.0, 19.5, 12.0]) == 4.0
    assert mention(17.0) == "Très bien"
    assert mention(14.0) == "Bien"
    assert mention(12.5) == "Assez bien"
    assert mention(10.0) == "Passable"
    assert mention(8.5) == "Insuffisant"
    print("Tous les tests sont passés.")

if __name__ == "__main__":
    run_tests()