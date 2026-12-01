#│∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷│#
#   ______________________________________________________________   #
#   |~+~===~+==<>==+~===~+~===~+==<>==+~===~+~===~+==<>==+~===~+~|   #
#   |  <<  <<  <>  <|   Advent  of  Code  2026   |>  <>  >>  >>  |   #
#   |~+~===~+==<>==+~===~+~===~+==<>==+~===~+~===~+==<>==+~===~+~|   #
#   | + ::|  Day  1  |:: + ::|  Jesse Williams  ∕  xram64  |:: + |   #
#   |~+~===~+==<>==+~===~+~===~+==<>==+~===~+~===~+==<>==+~===~+~|   #
#   '^^^^"^^^^'^^^^"^^^^'^^^^"^^^^||^^^^"^^^^'^^^^"^^^^'^^^^"^^^^'   #
#             __.-----------.___________________________             #
#            |  |  Answers  |   Part 1: 145344468       |            #
#            |  `-----------'   Part 2: 11290448        |            #
#            `------------------------------------------'            #
#│∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷│#

from collections import defaultdict

def Setup(filename):
    with open(filename) as f:
        input = f.readlines()
    return [line.strip() for line in input]


#╷----------.
#│  Part 1  │
#╵----------'
def Part1(input):
    # Count occurrences of ID numbers
    id_counts: dict[int, int] = defaultdict(int)
    for id in input:
        id_counts[int(id)] += 1
    
    # Sort ID numbers by count
    unique_ids = list(id_counts.keys())
    unique_ids.sort(key=lambda x:id_counts[x], reverse=True)
    
    # Multiply three most common ID numbers
    return unique_ids[0] * unique_ids[1] * unique_ids[2]


#╷----------.
#│  Part 2  │
#╵----------'
def Part2(input):
    # Count occurrences of ID numbers
    id_counts: dict[int, int] = defaultdict(int)
    for id in input:
        id_counts[int(id)] += 1
    
    # Sort ID numbers by count
    unique_ids = list(id_counts.keys())
    unique_ids.sort(key=lambda x:id_counts[x], reverse=False)
    
    # Multiply three least common ID numbers
    return unique_ids[0] * unique_ids[1] * unique_ids[2]


if __name__ == "__main__":
    input = Setup('day01_input.txt')
    
    print(f"[Part 1] Product of three most common ID numbers: {Part1(input)}")
    
    print(f"[Part 2] Product of three least common ID numbers: {Part2(input)}")