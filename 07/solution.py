# end part of this solution was vibecoded cause i did not want to fuck around with python structures

from collections import defaultdict, deque
from fractions import Fraction

input_path = "input.txt"

with open(input_path, "r") as file:
  lines = file.read().splitlines()

known: dict[str, tuple[int, int]] = {}
# Each equation is [coeffs_dict, rhs_x, rhs_y] representing sum(c * var) = (rhs_x, rhs_y)
equations: list[tuple[dict[str, int], int, int]] = []


def add_equation(terms: list[tuple[str, int]], rhs_x: int, rhs_y: int) -> None:
  coeffs: dict[str, int] = defaultdict(int)
  for var, c in terms:
    coeffs[var] += c
  coeffs = {v: c for v, c in coeffs.items() if c != 0}
  equations.append((coeffs, rhs_x, rhs_y))


for line in lines:
  key, _, op, rest = line.split(" ", 3)
  match op:
    case "at":
      x, y = map(int, rest.split(","))
      known[key] = (x, y)

    case "between":
      parts = rest.split(" ")
      left, right = parts[0], parts[2]
      add_equation([(key, 2), (left, -1), (right, -1)], 0, 0)

    case _:
      origin = rest.split(" ")[1]
      dx, dy = map(int, op.split(","))
      add_equation([(key, 1), (origin, -1)], dx, dy)


def solve_all(
  known: dict[str, tuple[int, int]],
  equations: list[tuple[dict[str, int], int, int]],
) -> dict[str, tuple[int, int]]:
  resolved = dict(known)

  # 1. Propagate any equation reduced to a single unknown
  changed = True
  while changed:
    changed = False
    remaining = []
    for coeffs, rx, ry in equations:
      unknowns = []
      for var, c in coeffs.items():
        if var in resolved:
          vx, vy = resolved[var]
          rx -= c * vx
          ry -= c * vy
        else:
          unknowns.append((var, c))

      if len(unknowns) == 0:
        continue
      if len(unknowns) == 1:
        var, c = unknowns[0]
        resolved[var] = (rx // c, ry // c)
        changed = True
      else:
        remaining.append((dict(unknowns), rx, ry))
    equations = remaining

  return resolved, equations


def solve_target(
  target: str,
  resolved: dict[str, tuple[int, int]],
  equations: list[tuple[dict[str, int], int, int]],
) -> tuple[int, int] | None:
  if target in resolved:
    return resolved[target]

  # 2. Collect only the connected component of equations reachable from target
  var_to_eqs: dict[str, list[int]] = defaultdict(list)
  for idx, (coeffs, _, _) in enumerate(equations):
    for var in coeffs:
      var_to_eqs[var].append(idx)

  if target not in var_to_eqs:
    return None

  comp_vars = [target]
  seen_vars = {target}
  seen_eqs: set[int] = set()
  queue = deque([target])

  while queue:
    curr = queue.popleft()
    for eq_idx in var_to_eqs[curr]:
      if eq_idx in seen_eqs:
        continue
      seen_eqs.add(eq_idx)
      for nxt in equations[eq_idx][0]:
        if nxt not in seen_vars:
          seen_vars.add(nxt)
          comp_vars.append(nxt)
          queue.append(nxt)

  col_idx = {var: i for i, var in enumerate(comp_vars)}
  num_vars = len(comp_vars)

  # 3. Exact Gauss-Jordan elimination over Fraction (target is column 0)
  matrix: list[list[Fraction]] = []
  for eq_idx in seen_eqs:
    coeffs, rx, ry = equations[eq_idx]
    row = [Fraction(0)] * (num_vars + 2)
    for var, c in coeffs.items():
      row[col_idx[var]] = Fraction(c)
    row[num_vars] = Fraction(rx)
    row[num_vars + 1] = Fraction(ry)
    matrix.append(row)

  pivot_row = 0
  for col in range(num_vars):
    sel = next((r for r in range(pivot_row, len(matrix)) if matrix[r][col] != 0), None)
    if sel is None:
      continue
    matrix[pivot_row], matrix[sel] = matrix[sel], matrix[pivot_row]

    pivot_val = matrix[pivot_row][col]
    for c in range(col, num_vars + 2):
      matrix[pivot_row][c] /= pivot_val

    for r in range(len(matrix)):
      if r != pivot_row and matrix[r][col] != 0:
        factor = matrix[r][col]
        for c in range(col, num_vars + 2):
          matrix[r][c] -= factor * matrix[pivot_row][c]

    pivot_row += 1
    if pivot_row == len(matrix):
      break

  if matrix and matrix[0][0] == 1:
    return (int(matrix[0][num_vars]), int(matrix[0][num_vars + 1]))
  return None


resolved, unresolved_eqs = solve_all(known, equations)

print("Location of shovel:")
print(solve_target("SHOVEL", resolved, unresolved_eqs))

print("Location of X:")
print(solve_target("X", resolved, unresolved_eqs))