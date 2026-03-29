#!/usr/bin/env python3
"""chord_gen - Music chord and scale generator."""
import sys

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

SCALES = {
    "major": [0, 2, 4, 5, 7, 9, 11],
    "minor": [0, 2, 3, 5, 7, 8, 10],
    "pentatonic": [0, 2, 4, 7, 9],
    "blues": [0, 3, 5, 6, 7, 10],
    "dorian": [0, 2, 3, 5, 7, 9, 10],
    "mixolydian": [0, 2, 4, 5, 7, 9, 10],
    "harmonic_minor": [0, 2, 3, 5, 7, 8, 11],
    "chromatic": list(range(12)),
}

CHORDS = {
    "maj": [0, 4, 7],
    "min": [0, 3, 7],
    "dim": [0, 3, 6],
    "aug": [0, 4, 8],
    "7": [0, 4, 7, 10],
    "maj7": [0, 4, 7, 11],
    "min7": [0, 3, 7, 10],
    "sus2": [0, 2, 7],
    "sus4": [0, 5, 7],
    "9": [0, 4, 7, 10, 14],
}

def note_index(name):
    return NOTES.index(name)

def get_scale(root, scale_name):
    idx = note_index(root)
    intervals = SCALES[scale_name]
    return [NOTES[(idx + i) % 12] for i in intervals]

def get_chord(root, chord_type):
    idx = note_index(root)
    intervals = CHORDS[chord_type]
    return [NOTES[(idx + i) % 12] for i in intervals]

def chord_progression(root, scale_name, degrees):
    scale = get_scale(root, scale_name)
    major_pattern = ["maj", "min", "min", "maj", "maj", "min", "dim"]
    minor_pattern = ["min", "dim", "maj", "min", "min", "maj", "maj"]
    pattern = minor_pattern if scale_name == "minor" else major_pattern
    result = []
    for d in degrees:
        idx = d - 1
        chord_root = scale[idx % len(scale)]
        chord_type = pattern[idx % len(pattern)]
        result.append((chord_root, chord_type, get_chord(chord_root, chord_type)))
    return result

def intervals_to_name(intervals):
    for name, ints in CHORDS.items():
        if ints == intervals:
            return name
    return "unknown"

def test():
    c_major = get_scale("C", "major")
    assert c_major == ["C", "D", "E", "F", "G", "A", "B"]
    a_minor = get_scale("A", "minor")
    assert a_minor == ["A", "B", "C", "D", "E", "F", "G"]
    c_maj = get_chord("C", "maj")
    assert c_maj == ["C", "E", "G"]
    a_min = get_chord("A", "min")
    assert a_min == ["A", "C", "E"]
    g7 = get_chord("G", "7")
    assert g7 == ["G", "B", "D", "F"]
    prog = chord_progression("C", "major", [1, 5, 6, 4])
    assert len(prog) == 4
    assert prog[0][0] == "C" and prog[0][1] == "maj"
    assert prog[1][0] == "G" and prog[1][1] == "maj"
    assert prog[2][0] == "A" and prog[2][1] == "min"
    assert prog[3][0] == "F" and prog[3][1] == "maj"
    blues = get_scale("E", "blues")
    assert len(blues) == 6
    assert intervals_to_name([0, 4, 7]) == "maj"
    assert intervals_to_name([0, 3, 7]) == "min"
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("chord_gen: Chord/scale generator. Use --test")
