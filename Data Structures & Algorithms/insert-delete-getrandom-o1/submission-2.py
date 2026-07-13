class RandomizedSet:

    def __init__(self):
        self.numList = []
        self.numMap = {}

    def insert(self, val: int) -> bool:
        if val in self.numMap:
            return False

        self.numList.append(val)
        self.numMap[val] = len(self.numList) - 1
        return True

    def remove(self, val: int) -> bool:
        if val in self.numMap:
            indexOfVal = self.numMap[val]
            lastVal = self.numList[-1]
            self.numList[indexOfVal] = lastVal
            self.numList.pop()

            self.numMap[lastVal] = indexOfVal
            del self.numMap[val]
            return True
        return False


    def getRandom(self) -> int:
        return random.choice(self.numList)

#Your RandomizedSet object will be instantiated and called as such:
#obj = RandomizedSet()
#param_1 = obj.insert(val)
#param_2 = obj.remove(val)
#param_3 = obj.getRandom()