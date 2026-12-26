def to_slug(text):
    return '-'.join(''.join(ch.lower() if ch.isalnum() else ' ' for ch in text).split())
