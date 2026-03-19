import os
from classes.main import Main
from classes.dataManager import DM

obj = None
dL = "data"                  # data location
lDL = "data/locationalData"  # locational data location

obj = Main(dL, lDL, DM)
