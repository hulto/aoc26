from dataclasses import dataclass


input = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76
]
f = open("./day2-input.txt")
input = map(int, f.read().split("\n"))

top_3 = {}

for i in input:
    if i in top_3:
        top_3[i] += 1
    else:
        top_3[i] = 1

@dataclass
class Result:
    id: int
    count: int

top_one = Result(0,99)
top_two = Result(0,99)
top_three = Result(0,99)

print(top_3)

for k,v in top_3.items():
    print(f"k: {k}, v: {v}")
    if v < top_one.count:
        top_three = top_two
        top_two = top_one
        top_one = Result(k, v)
        print(f"#1 replacing {top_one.id} ({top_one.count}) with {k} ({v})")
    elif v < top_two.count:
        top_three = top_two
        top_two = Result(k, v)
        print(f"#2 replacing {top_one.id} ({top_one.count}) with {k} ({v})")
    elif v < top_three.count:
        top_three = Result(k, v)
        print(f"#3 replacing {top_one.id} ({top_one.count}) with {k} ({v})")

print(top_one)
print(top_two)
print(top_three)

print(top_one.id * top_two.id * top_three.id)