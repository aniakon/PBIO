"""
s32252
7.05.2026
Program realizuje 4 pierwsze zadania z pliku zadań w oddzielnie przygotowanych funkcjach
Zad 1 - generate_batch - generowanie sekwencji w pętli
Zad 2 - validate_percentages - weryfikacja procentowego rozkładu nukleotydów
Zad 3 - find_pattern - wyszukanie motywu w sekwencji
Zad 4 - complementary_seq i reverse_complementary_seq - tworzenie nici komplementarnej i odwrotnie komplementarnej
"""

import random


def generate_sequence(length: int) -> str:
    """Zwraca losową sekwencję DNA o zadanej długości."""
    result = ""
    nucleotides = ["A", "C", "G", "T"]

    for i in range(length):
        result += random.choice(nucleotides)

    return result


def calculate_stats(sequence: str) -> dict:
    """Zwraca słownik ze statystykami sekwencji.
    Klucze: "A", "C", "G", "T" (wartości float, %),
           "GC" (wartość float, %)."""
    counts = {"A": 0, "C": 0, "G": 0, "T": 0}

    for letter in sequence:
        if letter in counts:
            counts[letter] += 1

    length = len(sequence)

    dictionary = {}
    for key in counts:
        dictionary[key] = counts[key] / length * 100

    dictionary["GC"] = dictionary["G"] + dictionary["C"]

    return dictionary


def insert_name(sequence: str, name: str) -> str:
    """Wstawia imię w losową pozycję sekwencji.
    Imię zapisane małymi literami."""
    rand = random.randrange(len(sequence) + 1)
    result = sequence[:rand] + name.lower() + sequence[rand:]

    return result


def format_fasta(seq_id: str, description: str,
                 sequence: str, line_width: int = 80) -> str:
    """Zwraca sformatowany rekord FASTA jako string."""
    header = f">{seq_id} {description}"

    lines = []
    for i in range(0, len(sequence), line_width):
        lines.append(sequence[i:i + line_width])

    result = header + "\n" + "\n".join(lines)

    return result


def validate_positive_int(prompt: str,
                          min_val: int = 1,
                          max_val: int = 100_000) -> int:
    """Pobiera od użytkownika liczbę całkowitą z zakresu.
    W przypadku błędu powtarza pytanie."""
    while True:
        try:
            value = int(input(prompt))

            if min_val <= value <= max_val:
                return value

        except ValueError:
            pass

        print(
            f"Błąd: wartość musi być liczbą całkowitą "
            f"z zakresu [{min_val}, {max_val}]."
        )

def validate_seq_id(text: str) -> str:
    "Waliduje czy nie ma białych znaków"
    while True:
        seq_id = input(text)
        if seq_id != "" and " " not in seq_id:
            return seq_id
        print("Seq_id nie może być puste ani zawierać białych znaków.")

def generate_batch(count: int,
                         length: int,
                         file_name: str = "sequences.fasta") -> None:
    """Generuje {count} sekwencji, każda o długości {length} i zapisuje do pliku"""
    with open(file_name, "w", encoding="utf-8") as file:
        for i in range(1, count + 1):
            seq_id = f"Seq_{i:03d}"
            description = "Sekwencja " + seq_id
            sequence = generate_sequence(length)

            fasta = format_fasta(seq_id, description, sequence)
            file.write(fasta + "\n\n")
    print(f"Wygenerowano {count} sekwencji i zapisadno do {file_name} pliku.")

def validate_percentages(A: int, C: int, G: int, T: int) -> bool:
    """Sprawdza, czy suma podanych rozkładów wynosi 100%."""
    if (A + C + G + T) != 100:
        return False
    return True

def find_pattern(sequence: str, pattern: str):
    """Znajduje wystąpienia podanego patternu i zwraca indeksy początkowe każdego wystąpienia, indeksowanie od 1."""
    result = []
    pattern = pattern.upper()

    if len(pattern) < 1 or len(pattern) > len(sequence):
        return []

    for i in range(len(sequence) - len(pattern) + 1):
        if sequence[i:i + len(pattern)] == pattern:
            result.append(i + 1)

    return result

    # fourth exercise
def complementary_seq(sequence: str):
    """Zwraca sekwencję komplementarną."""
    complementary = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C"
    }
    result = ""
    for nucleotide in sequence:
        if nucleotide.upper() in complementary:
            result += complementary[nucleotide.upper()]
        else:
            result += nucleotide

    return result

def reverse_complementary_seq(sequence: str):
    """Zwraca sekwencję odwrotnie komplementarną"""

    complement = complementary_seq(sequence)

    return complement[::-1]


def save_fasta_with_complements(seq_id: str, description: str,
                                sequence_with_name: str, sequence: str,
                                file_name: str) -> None:
    """Zapisuje główną sekwencję oraz komplementarną i odwrotnie komplementarną do pliku FASTA."""
    comp = complementary_seq(sequence)
    rev_comp = reverse_complementary_seq(sequence)

    fasta_main = format_fasta(seq_id, description, sequence_with_name)
    fasta_comp = format_fasta(seq_id + "_comp", "Sekwencja komplementarna", comp)
    fasta_rev_comp = format_fasta(seq_id + "_revcomp", "Sekwencja odwrotnie komplementarna", rev_comp)

    with open(file_name, "w", encoding="utf-8") as file:
        file.write(fasta_main + "\n\n")
        file.write(fasta_comp + "\n\n")
        file.write(fasta_rev_comp + "\n")

def main():
    """Główna funkcja programu."""
    length = validate_positive_int("Podaj długość sekwencji: ")

    seq_id = validate_seq_id("Podaj ID sekwencji: ")
    description = input("Podaj opis sekwencji: ")
    name = input("Podaj imię: ")

    sequence = generate_sequence(length)

    stats = calculate_stats(sequence)

    sequence_with_name = insert_name(sequence, name)

    file_name = seq_id + ".fasta"
    save_fasta_with_complements(seq_id, description, sequence_with_name, sequence, file_name)
    print()
    print(f"Sekwencja zapisana do pliku: {file_name}")

    print()
    print(f"Statystyki sekwencji (n={length}):")
    print(f"  A: {stats['A']:.2f}%")
    print(f"  C: {stats['C']:.2f}%")
    print(f"  G: {stats['G']:.2f}%")
    print(f"  T: {stats['T']:.2f}%")
    print(f"  GC-content: {stats['GC']:.2f}%")

    # first exercise
    count = validate_positive_int("Podaj liczbę sekwencji: ")
    length = validate_positive_int("Podaj długość sekwencji: ")
    file_name = input("Podaj nazwę pliku:")
    generate_batch(count=count, length=length, file_name=file_name)

    # second exercise
    A = validate_positive_int("A (%): ", min_val=0, max_val=100)
    C = validate_positive_int("C (%): ", min_val=0, max_val=100)
    G = validate_positive_int("G (%): ", min_val=0, max_val=100)
    T = validate_positive_int("T (%): ", min_val=0, max_val=100)
    print(validate_percentages(A, C, G, T))

    # third exercise
    sequence = generate_sequence(300)
    pattern = input("Podaj motyw: ")
    thirdRes = find_pattern(sequence=sequence, pattern=pattern)
    print(f"Pattern {pattern} has these beginning indexes {thirdRes}")

    # fourth exercise
    print(complementary_seq(sequence=sequence))
    print(reverse_complementary_seq(sequence=sequence))


if __name__ == "__main__":
    main()