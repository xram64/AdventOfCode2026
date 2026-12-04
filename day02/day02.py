#│∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷│#
#   ______________________________________________________________   #
#   |~+~===~+==<>==+~===~+~===~+==<>==+~===~+~===~+==<>==+~===~+~|   #
#   |  <<  <<  <>  <|   Advent  of  Code  2026   |>  <>  >>  >>  |   #
#   |~+~===~+==<>==+~===~+~===~+==<>==+~===~+~===~+==<>==+~===~+~|   #
#   | + ::|  Day  2  |:: + ::|  Jesse Williams  ∕  xram64  |:: + |   #
#   |~+~===~+==<>==+~===~+~===~+==<>==+~===~+~===~+==<>==+~===~+~|   #
#   '^^^^"^^^^'^^^^"^^^^'^^^^"^^^^||^^^^"^^^^'^^^^"^^^^'^^^^"^^^^'   #
#             __.-----------.___________________________             #
#            |  |  Answers  |   Part 1: 3225            |            #
#            |  `-----------'   Part 2: 5455            |            #
#            `------------------------------------------'            #
#│∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷│#


from enum import Enum
from collections import Counter

def Setup(filename):
    with open(filename) as f:
        input = f.readlines()
    return [line.strip() for line in input]

class Waypoint(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5

def convert_to_waypoint(wp: str) -> Waypoint|None:
    if wp == 'r': return Waypoint.r
    elif wp == 'o': return Waypoint.o
    elif wp == 'y': return Waypoint.y
    elif wp == 'g': return Waypoint.g
    elif wp == 'b': return Waypoint.b
    elif wp == 'v': return Waypoint.v
    else: return None

def distance_to_waypoint(from_wp: Waypoint, to_wp: Waypoint):
    dist = (to_wp.value - from_wp.value) % 6
    return dist if (dist > 0) else 6

def get_furthest_waypoint(current_wp: Waypoint, available_wps: Counter) -> Waypoint:
    # Determine furthest available waypoint from the given position.
    furthest_wp = None
    furthest_dist = 0
    
    for wp in available_wps.keys():
        if available_wps[wp] > 0 and distance_to_waypoint(current_wp, wp) > furthest_dist:
                furthest_wp = wp
                furthest_dist = distance_to_waypoint(current_wp, wp)
    
    if not furthest_wp: raise Exception('No furthest waypoint found')
    return furthest_wp


#╷----------.
#│  Part 1  │
#╵----------'
def Part1(input):
    instructions: list[str] = list(input[0])
    current_wp = Waypoint.r  # Start at 'r'
    
    total_distance = 0
    
    for next_instruction in instructions:
        # Calculate the distance to this waypoint, then update the robot's position.
        next_wp = convert_to_waypoint(next_instruction)
        if not next_wp: raise Exception('Invalid instruction')
        
        total_distance += distance_to_waypoint(current_wp, next_wp)
        current_wp = next_wp
        
    return total_distance


#╷----------.
#│  Part 2  │
#╵----------'
def Part2(input):
    instructions_str: list[str] = list(input[0])
    instructions = [convert_to_waypoint(inst) for inst in instructions_str]
    
    # Treat the program as a pool of waypoint choices, which can be taken in any order.
    available_instructions = Counter(instructions)
    
    current_wp = Waypoint.r  # Start at 'r'
    total_distance = 0
    while available_instructions.total() > 0:
        # Determine furthest available waypoint.
        furthest_wp = get_furthest_waypoint(current_wp, available_instructions)
        
        # Update total distance, current waypoint, and available instruction pool.
        total_distance += distance_to_waypoint(current_wp, furthest_wp)
        current_wp = furthest_wp
        available_instructions.subtract([furthest_wp])

    return total_distance


if __name__ == "__main__":
    input = Setup('day02_input.txt')
    
    print(f"[Part 1] Total distance traveled for this program: {Part1(input)}")
    
    print(f"[Part 2] Total distance traveled for this rearranged program: {Part2(input)}")