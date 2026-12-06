#│∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷│#
#   ______________________________________________________________   #
#   |~+~===~+==<>==+~===~+~===~+==<>==+~===~+~===~+==<>==+~===~+~|   #
#   |  <<  <<  <>  <|   Advent  of  Code  2026   |>  <>  >>  >>  |   #
#   |~+~===~+==<>==+~===~+~===~+==<>==+~===~+~===~+==<>==+~===~+~|   #
#   | + ::|  Day  3  |:: + ::|  Jesse Williams  ∕  xram64  |:: + |   #
#   |~+~===~+==<>==+~===~+~===~+==<>==+~===~+~===~+==<>==+~===~+~|   #
#   '^^^^"^^^^'^^^^"^^^^'^^^^"^^^^||^^^^"^^^^'^^^^"^^^^'^^^^"^^^^'   #
#             __.-----------.___________________________             #
#            |  |  Answers  |   Part 1: 427             |            #
#            |  `-----------'   Part 2: 2675            |            #
#            `------------------------------------------'            #
#│∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷▶◀∷∷∷∷∷∷∷∷∷∷∷∷∷∷∷│#

#|•...| Notes |...•|#
# • Iterate through all tree cells in grid, testing each as the upper-left corner of a square.
# • For a given upper-left test tree, scan the rest of the row for the next tree, then iterate
#   through each subsequent row, searching for a matching pair to complete the square.


import numpy as np

def Setup(filename):
    with open(filename) as f:
        input = f.readlines()
    return [line.strip() for line in input]

class TreeSquare():
    NW_tree:tuple[int,int] = (-1, -1)
    NE_tree:tuple[int,int] = (-1, -1)
    SE_tree:tuple[int,int] = (-1, -1)
    SW_tree:tuple[int,int] = (-1, -1)
    
    def __init__(self, NW_tree:tuple[int,int], NE_tree:tuple[int,int], SE_tree:tuple[int,int], SW_tree:tuple[int,int]):
        self.NW_tree = NW_tree
        self.NE_tree = NE_tree
        self.SE_tree = SE_tree
        self.SW_tree = SW_tree
    
    def __str__(self) -> str:
        return f"({self.NW_tree}, {self.NE_tree}, {self.SE_tree}, {self.SW_tree})"


#╷----------.
#│  Part 1  │
#╵----------'
def Part1(input):
    TREE = '#'
    forest = np.array([list(line) for line in input])
    
    tree_squares:list[TreeSquare] = []

    # Construct a list of tree positions, as (r, c) coordinates.
    trees: list[tuple[int,int]] = []
    for row in range(forest.shape[0]):
        for col in range(forest.shape[1]):
            if forest[row, col] == TREE: trees.append((row, col))

    # Iterate through tree positions and check for another tree in the same row.
    for NW_tree in trees:
        (NW_tree_row, NW_tree_col) = NW_tree
        
        # Boundary checks
        if NW_tree_col >= forest.shape[1] - 1:
            continue
        if NW_tree_row >= forest.shape[0] - 2:
            continue
        
        # Collect all subsequent trees in the same row as this candidate NW tree.
        NE_trees: list[tuple[int,int]] = []
        N_trees_iter = np.nditer(forest[NW_tree_row, NW_tree_col+1:], flags=['f_index'])
        for cell in N_trees_iter:
            if cell == TREE:
                NE_trees.append((NW_tree_row, N_trees_iter.index + NW_tree_col+1))
        
        # For the selected NW tree, scan the list of candidate NE trees.
        # For each NE tree, search for any subsequent row that forms a square with these trees.
        for NE_tree in NE_trees:
            NE_tree_row, NE_tree_col = NE_tree
            
            for S_row_offset, S_trees_row in enumerate(forest[NW_tree_row+1:]):
                if (
                    S_trees_row[NW_tree_col] == TREE and    # Tree directly below NW tree
                    S_trees_row[NE_tree_col] == TREE        # Tree directly below NE tree
                ):
                    SW_tree = (NW_tree_row+1 + S_row_offset, NW_tree_col)
                    SE_tree = (NW_tree_row+1 + S_row_offset, NE_tree_col)
                    
                    # Before adding to the list, make sure this is a SQUARE of trees, not just a rectangle.
                    if abs(NW_tree[1] - NE_tree[1]) == abs(NW_tree[0] - SW_tree[0]):
                        tree_squares.append(TreeSquare(NW_tree, NE_tree, SE_tree, SW_tree))
    
    return len(tree_squares)


#╷----------.
#│  Part 2  │
#╵----------'
def Part2(input):
    # For each (NW) tree, find every other tree to the right and on the same row or below.
    # Calculate the [row, col] distance that must be moved to get to the new tree.
    # Check the positions following the same (rotated) moves to confirm whether a square can be completed.
    
    TREE = '#'
    forest = np.array([list(line) for line in input])
    
    tree_squares:list[TreeSquare] = []

    # Construct a list of tree positions, as (r, c) coordinates.
    trees: list[tuple[int,int]] = []
    for row in range(forest.shape[0]):
        for col in range(forest.shape[1]):
            if forest[row, col] == TREE: trees.append((row, col))

    # Iterate through tree positions and check for another tree in the same row.
    for NW_tree in trees:
        (NW_tree_row, NW_tree_col) = NW_tree
        
        # Boundary checks
        if NW_tree_col >= forest.shape[1] - 1:
            continue
        if NW_tree_row >= forest.shape[0] - 2:
            continue
        
        # Collect all subsequent trees in this or lower rows and rightward columns as this candidate NW tree.
        N_trees_iter = np.nditer(forest[NW_tree_row:, NW_tree_col+1:], flags=['multi_index'])
        for NE_tree_cell in N_trees_iter:
            NE_tree_offset: tuple[int,int] = N_trees_iter.multi_index  # type: ignore
            NE_tree = (NW_tree_row + NE_tree_offset[0], NW_tree_col+1 + NE_tree_offset[1])
            
            if NE_tree_cell == TREE:
                # When a candidate NE tree is found, calculate the distance pattern (exact steps horizontally and vertically).
                dist_right = NE_tree[1] - NW_tree[1]
                dist_down = NE_tree[0] - NW_tree[0]
                
                # Check last two square vertex positions relative to this candidate NW/NE pair.
                SE_tree = (NE_tree[0] + dist_right, NE_tree[1] - dist_down)  # ↓←
                SW_tree = (SE_tree[0] - dist_down, SE_tree[1] - dist_right)  # ←↑
                
                # Boundary checks
                if SE_tree[0] >= forest.shape[0] or SE_tree[1] >= forest.shape[1] or SW_tree[0] >= forest.shape[0] or SW_tree[1] >= forest.shape[1]:
                    continue
                if SE_tree[0] < 0 or SE_tree[1] < 0 or SW_tree[0] < 0 or SW_tree[1] < 0:
                    continue
                
                if forest[SE_tree] == TREE and forest[SW_tree] == TREE:
                    tree_squares.append(TreeSquare(NW_tree, NE_tree, SE_tree, SW_tree))
            
    return len(tree_squares)

if __name__ == "__main__":
    input = Setup('day03_input.txt')
    
    print(f"[Part 1] Number of tree squares in map: {Part1(input)}")
    
    print(f"[Part 2] Number of tree squares with rotation in map: {Part2(input)}")