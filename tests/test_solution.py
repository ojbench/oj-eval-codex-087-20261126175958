"""Compare the executable with direct simulation and check large inputs."""
import subprocess
import sys


def run(depth, balls):
    result = subprocess.run(
        [sys.argv[1]], input=f"{depth} {balls}\n", text=True,
        capture_output=True, check=True,
    )
    lines = result.stdout.splitlines()
    assert len(lines) == 2
    return int(lines[0]), list(map(int, lines[1].split()))


for depth in range(1, 8):
    switches = [0] * (1 << depth)
    for balls in range(1, 301):
        node = 1
        for level in range(depth):
            previous = switches[node]
            switches[node] ^= 1
            if level + 1 < depth:
                node = node * 2 + previous
        assert run(depth, balls) == (node, switches[1 << (depth - 1):])

for depth in (1, 2, 10, 20):
    for balls in (999999999, 1000000000):
        position, states = run(depth, balls)
        leaves = 1 << (depth - 1)
        assert len(states) == leaves
        # Leaves are reached in bit-reversed order, repeating every cycle.
        last = int(format((balls - 1) % leaves, f"0{depth - 1}b")[::-1], 2)
        assert position == leaves + last
        cycles, remainder = divmod(balls, leaves)
        expected = [cycles % 2] * leaves
        for index in range(remainder):
            leaf = int(format(index, f"0{depth - 1}b")[::-1], 2)
            expected[leaf] ^= 1
        assert states == expected

print("Passed 2,100 simulation comparisons and 8 large-input checks.")
