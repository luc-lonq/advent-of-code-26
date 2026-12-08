wp = ['r', 'o', 'y', 'g', 'b', 'v']
steps = 0


# part 1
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


# part 2
steps = 0
gap = 6
wp = ['r', 'o', 'y', 'g', 'b', 'v']

n_wp = {
  'r': 0,
  'o': 0,
  'y': 0,
  'g': 0,
  'b': 0,
  'v': 0
}

with open("input.txt", "r") as f:
  for l in f:
    for c in l:
      n_wp[c] += 1

    while True:
      if n_wp[wp[0]] > 0:
        steps += gap
        n_wp[wp[0]] -= 1
        gap = 6
      else:
        wp.insert(0, wp.pop())
        gap -= 1
      if gap == 0:
        break

    print(steps)
