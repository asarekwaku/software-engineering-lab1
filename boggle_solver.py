"""
NAME: Kwaku Asare
SID: 003129652

Boggle Solver Implementation
"""


class Boggle:
    def __init__(self, grid, dictionary):
        """Constructor: initialize grid, dictionary, and solutions list"""
        self.grid = grid
        self.original_dict = dictionary                     # keep original case for output
        self.dictionary = set(w.lower() for w in dictionary)  # store lowercase for lookup
        self.solutions = set()
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def setGrid(self, grid):
        """Setter for grid"""
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def setDictionary(self, dictionary):
        """Setter for dictionary"""
        self.original_dict = dictionary
        self.dictionary = set(w.lower() for w in dictionary)

    def getSolution(self):
        """Find all valid words in grid that exist in dictionary"""
        if not self.grid or not self.dictionary:
            return []

        visited = [[False for _ in range(self.cols)] for _ in range(self.rows)]
        for r in range(self.rows):
            for c in range(self.cols):
                self._dfs(r, c, "", visited)

        # return in original dictionary casing, sorted
        return sorted(list(self.solutions))

    def _dfs(self, r, c, prefix, visited):
        """Depth-first search from a cell"""
        if r < 0 or c < 0 or r >= self.rows or c >= self.cols:
            return
        if visited[r][c]:
            return

        word = prefix + self.grid[r][c]

        # stop early if no dictionary word starts with current prefix
        if not self._isPrefix(word):
            return

        # if valid word, add in dictionary's original case
        if len(word) >= 3 and word.lower() in self.dictionary:
            for orig in self.original_dict:
                if orig.lower() == word.lower():
                    self.solutions.add(orig)

        visited[r][c] = True

        # explore all 8 directions
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr != 0 or dc != 0:
                    self._dfs(r + dr, c + dc, word, visited)

        visited[r][c] = False

    def _isPrefix(self, prefix):
        """Check if any word in dictionary starts with this prefix"""
        prefix = prefix.lower()
        for word in self.dictionary:
            if word.startswith(prefix):
                return True
        return False


def main():
    # Example grid and dictionary
    grid = [["T", "W", "Y", "R"],
            ["E", "N", "P", "H"],
            ["G", "Z", "Qu", "R"],
            ["O", "N", "T", "A"]]

    dictionary = ["art", "ego", "gent", "get", "net", "new", "newt", 
                  "prat", "pry", "qua", "quart", "quartz", "rat", 
                  "tar", "tarp", "ten", "went", "wet", "stont", "stqura"]

    mygame = Boggle(grid, dictionary)
    print(mygame.getSolution())


if __name__ == "__main__":
    main()
