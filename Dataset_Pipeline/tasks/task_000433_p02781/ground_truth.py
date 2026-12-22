  while True:
    for K in range(1, 4):
      expected = solve_correct_but_slow(N, K)
      output = solve(N, K)


      if output == expected:
        # print('   N, K, expected, output:', end=' ')
        # print(N, K, expected, output)
        continue

      print()
      print('N, K, expected, output:', end=' ')
      print(N, K, expected, output)
      return
    N += 1
