L = int(input())
N = int(input())

lines = [input() for _ in range(N)]

limit = L - 3

total = 0
stop_line = None
stop_pos = None

for i, line in enumerate(lines):
    if total + len(line) >= limit:
        stop_line = i
        stop_pos = limit - total
        break
    total += len(line)

if stop_line is None:
    print("\n".join(lines))
else:
    result_lines = lines[:stop_line]
    result_lines.append(lines[stop_line][:stop_pos])
    print("\n".join(result_lines) + "...")