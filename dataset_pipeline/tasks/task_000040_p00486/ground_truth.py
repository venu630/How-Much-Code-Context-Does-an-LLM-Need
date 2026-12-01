    if lent == ans:
      if avx < ansx:
        ansx = avx
        ansy = avy
      elif avx == ansx:
        if avy < ansy:
          ansy = avy
    else:
      ansx = avx
      ansy = avy
