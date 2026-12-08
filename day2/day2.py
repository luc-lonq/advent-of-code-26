wp = ['r', 'o', 'y', 'g', 'b', 'v']
steps = 0
with open("input.txt", "r") as f:
  for l in f:
    for c in l:
      if wp[0] == c:
        steps += 6
        continue
      while wp[0] != c:
        wp.append(wp.pop(0))
        steps += 1

  print(steps)