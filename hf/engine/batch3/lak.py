LP = (85, 37, 130); LG = (253, 185, 39); BK = (20, 20, 20)
CHARS['cs'] = player('10', (100, 66, 46), LP, numcol=LG, stroke=BK, pants=LP, hair=(15, 10, 8), style='short', beard='stubble', trim=LG)
CHARS['luka'] = player('77', (238, 205, 180), LP, numcol=LG, stroke=BK, pants=LP, hair=(110, 75, 45), style='swoop', beard='stubble', big=True, trim=LG)
CHARS['ar'] = player('15', (240, 210, 190), LP, numcol=LG, stroke=BK, pants=LP, hair=(120, 85, 50), style='short', trim=LG)
CHARS['wk'] = player('14', (240, 210, 190), LP, numcol=LG, stroke=BK, pants=LP, hair=(125, 92, 58), style='short', beard='stubble', big=True, trim=LG)
CHARS['jj'] = coach((238, 205, 180), (30, 30, 40), hair=(110, 80, 50), style='short', beard='stubble', pants=(30, 30, 40))
for _k in ('cs', 'luka', 'ar', 'wk'): CHARS[_k]['bball'] = True
def hightop(d, x, fb, sc, col=(15, 10, 8)):
    hx, hy, S = sp(x, fb, sc, 450, 150); d.rounded_rectangle((hx - 135 * S, hy - 75 * S, hx + 135 * S, hy + 35 * S), int(45 * S), fill=col)
