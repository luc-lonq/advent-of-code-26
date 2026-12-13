data = []
squares = 0
with open("/home/long/Documents/personal-projects/advent-of-code-26/day3/input.txt", "r") as f:
  for l in f:
    data.append(l.rstrip('\n'))
  side = len(data)
  for x, l in enumerate(data):
    for y, c in enumerate(l):
      if c == '#' and (x < side - 1 or y < side - 1):
        for i in range(1, side - min(y, x)):
          if y + i >= side or x + i >= side:
            break

          if data[x+i][y] == '#' and data[x][y+i] == '#' and data[x+i][y+i] == '#':
            squares += 1


  print(squares)

  # part 2

  squares = 0

  for x, l in enumerate(data):
    for y, c in enumerate(l):
      if c == '#' and (x < side - 1 or y < side - 1):
        for i in range(1, side - min(y, x)):
          if y + i < side and x + i < side:
            if data[x+i][y] == '#' and data[x][y+i] == '#' and data[x+i][y+i] == '#':
              squares += 1
          for r in range(1, i):
            bottom_left_pos = (x+i-r, y-r) # (2, 1)
            top_right_pos = (x+r, y+i-r) # (4, 5)
            bottom_rigt_pos = (x+i, y+i-2*r) # (5, 2)
            if bottom_left_pos[0] < 0 or bottom_left_pos[1] < 0 or top_right_pos[0] < 0 or top_right_pos[1] < 0 or bottom_rigt_pos[0] < 0 or bottom_rigt_pos[1] < 0 or bottom_left_pos[0] >= side or bottom_left_pos[1] >= side or top_right_pos[0] >= side or top_right_pos[1] >= side or bottom_rigt_pos[0] >= side or bottom_rigt_pos[1] >= side:
              continue
            bottom_left = data[bottom_left_pos[0]][bottom_left_pos[1]]
            top_right = data[top_right_pos[0]][top_right_pos[1]]
            bottom_right = data[bottom_rigt_pos[0]][bottom_rigt_pos[1]]
            if bottom_left == '#' and top_right == '#' and bottom_right == '#':
              squares += 1
          
        
          


  print(squares)