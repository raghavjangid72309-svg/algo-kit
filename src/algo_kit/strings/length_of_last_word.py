def length_of_last_word(s):
    parts = s.split()
    return len(parts[-1]) if parts else 0
