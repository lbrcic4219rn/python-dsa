class Solution:
    def isPathCrossing(self, path: str) -> bool:
        visited = set()
        visited.add((0, 0))
        loc = (0, 0)
        for direction in path:
            match direction:
                case "N":
                    loc = (loc[0] + 1, loc[1])
                case "W":
                    loc = (loc[0], loc[1] - 1)
                case "E":
                    loc = (loc[0], loc[1] + 1)
                case "S":
                    loc = (loc[0] - 1, loc[1])
            if loc in visited:
                return True
            visited.add(loc)

        return False