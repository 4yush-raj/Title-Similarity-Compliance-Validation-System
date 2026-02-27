from rapidfuzz import fuzz
import jellyfish

def string_similarity(a, b):
    return fuzz.ratio(a, b)

def phonetic_similarity(a, b):
    return jellyfish.soundex(a) == jellyfish.soundex(b)