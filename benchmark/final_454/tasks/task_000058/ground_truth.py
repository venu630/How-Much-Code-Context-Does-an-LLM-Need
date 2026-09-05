            if a[i+1] == '+':
                tr = f(''.join(map(str, a[i+2:])), sf)
                if not tr is None:
                    tl += tr
                else:
                    tl = None
            else:
                tr = f(''.join(map(str, a[i+2:])), not sf)
                if not tr is None:
                    tl -= tr
                else:
                    tl = None
