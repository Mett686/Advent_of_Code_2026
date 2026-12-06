input_path = 'input.txt'

with open(input_path, 'r') as file:
  rules = file.read().splitlines()

connections = set()

for rule in rules:
  x, ys = rule.split('-')
  x = int(x)
  ys = [int(y) for y in ys.split(',')]
  for y in ys:
    connections.add((x, y))


class Node:
  __slots__ = ("id", "cnt", "connections")

  def __init__(self, id):
    self.id = id
    self.cnt = 0
    self.connections = set()

  def __repr__(self):
    return f"Node(id={self.id}, cnt={self.cnt}, connections={self.connections})"


def add_connection(node, target_id):
  if target_id not in node.connections and node.cnt < 4:
    node.connections.add(target_id)
    node.cnt += 1


def build_nodes(connections):
  grid = {}

  for id0, id1 in connections:
    # Create the nodes in the grid if they don't exist yet
    if id0 not in grid:
      grid[id0] = Node(id0)
    if id1 not in grid:
      grid[id1] = Node(id1)

    # Link them together (assuming undirected / two-way connections)
    add_connection(grid[id0], id1)
    add_connection(grid[id1], id0)

  return grid

def assemble_grid(nodes):
  used = set()

  top_left = next(n.id for n in nodes.values() if n.cnt == 2)
  top_row = [top_left]
  used.add(top_left)

  # Fill first row
  while True:
    curr = nodes[top_row[-1]]
    next_id = next(
      nid for nid in curr.connections
      if nid not in used and nodes[nid].cnt in (2, 3)
    )
    top_row.append(next_id)
    used.add(next_id)
    if nodes[next_id].cnt == 2:
      break

  width = len(top_row)
  grid = [top_row]

  # Fill remaining rows line by line until all nodes are placed
  while len(used) < len(nodes):
    prev_row = grid[-1]
    new_row = []

    for col in range(width):
      above = nodes[prev_row[col]]
      candidates = above.connections - used
      if col > 0:
        left = nodes[new_row[col - 1]]
        candidates &= left.connections
      below_id = next(iter(candidates))
      new_row.append(below_id)
      used.add(below_id)

    grid.append(new_row)

  return grid

def find_position(grid, target_id):
    for row_idx, row in enumerate(grid):
        for col_idx, cell_id in enumerate(row):
            if cell_id == target_id:
                return (row_idx, col_idx)
    return None

def find_positions(grid, target_ids):
  targets = set(target_ids)
  positions = {}

  for row_idx, row in enumerate(grid):
    for col_idx, cell_id in enumerate(row):
      if cell_id in targets:
        positions[cell_id] = (row_idx, col_idx)
        if len(positions) == len(targets):
          return positions  # Early exit once all are found

  return positions

def rotate90(positions, n):
  new_positions = dict()
  for id, (i, j) in positions.items():
    new_positions[id] = (j, n - 1 - i)

  return new_positions

def flip_vertical(positions, n):
  new_positions = dict()
  for id, (i, j) in positions.items():
    new_positions[id] = (n - 1 - i,j)

  return new_positions

def normalize_positions(positions):
    new_positions = {}
    min_x = min(x for x, y in positions.values())
    min_y = min(y for x, y in positions.values())

    for id, (x, y) in positions.items():
        new_positions[id] = (x - min_x, y - min_y)

    return new_positions


def check_orientation(positions, pattern):
  for id, val in pattern.items():
    if( positions[id] != val):
      return False

  return True

def find_2026(positions, target, n):
  norm_target = normalize_positions(target)

  for i in range(2):
    for j in range(4):
      sub_123 = {k: positions[k] for k in (1, 2, 3)}
      norm_123 = normalize_positions(sub_123)

      if check_orientation(norm_123, norm_target):
        dx = target[1][0] - positions[1][0]
        dy = target[1][1] - positions[1][1]
        x, y = positions[2026]
        return (x + dx, y + dy)

      positions = rotate90(positions, n)
    positions = flip_vertical(positions, n)

  return None

nodes = build_nodes(connections)
grid = assemble_grid(nodes)

print("Middle light ID:")
print(grid[len(grid)//2][len(grid[0])//2])

pos = find_positions(grid, [1,2,3,2026])
target = {1: (30, 47), 2: (59, 29), 3: (35, 56)}

y,x = find_2026(pos, target, len(grid))

print("Location of light with id 2026:")
print(str(x) + ',' + str(y))