def compress_string(s):
    if not s: return ''
    out = []; cur = s[0]; cnt = 1
    for c in s[1:]:
        if c == cur: cnt += 1
        else: out.append(f'{cur}{cnt}'); cur = c; cnt = 1
    out.append(f'{cur}{cnt}')
    return ''.join(out)
