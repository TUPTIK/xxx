import json

class DM():
    def __init__(self, LD, LDL):
        self.lD = LD
        self.lDL = LDL

    def gLD(self) -> list:       # get locational data keys list
        with open(f"{self.lDL}.json", "r", encoding="utf-8") as opened:
            opened = json.load(opened).keys()
            return opened
        
    def oD(self, loc) -> dict:   # open data
        with open(f"{self.lD}.json", "r", encoding="utf-8") as opened:
            opened = json.load(opened).keys()
            return opened
            
    def sND(self, name, data):   # safe new data
        pass


