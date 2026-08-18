import math
from itertools import permutations


# cretating an empty dict
class UniqueStrings: 
    def __init__(self, string):
        self.string = string
        self.count: dict[str, int] = {}

    def countFreq(self):
        for s in self.string:
            if s in self.count:
                self.count[s] += 1
            else:
                self.count[s] = 1
        return self.count

    def getUnique(self):
        count = self.countFreq()
        length = len(self.string)
        totalCount = math.factorial(length)
        for key, value in count.items():
            totalCount /= math.factorial(value)
        return totalCount

    def getPermutations(self):
        letters = list(self.string)
        perps = set(permutations(letters))
        return len(perps)
    
    def getCombinations(self, n, k):
        count = math.comb(n, k)
        return count

if __name__ == "__main__":
    uniqueStrings = UniqueStrings("mississippi")
    # print(uniqueStrings.getUnique() == uniqueStrings.getPermutations())
    print(uniqueStrings.getCombinations(52, 5))