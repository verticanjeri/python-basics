
import mymodule


print(mymodule.addTwoNumbs(3,7))
print(mymodule.display_info("vertica","Python"))
from mymodule import addTwoNumbs,display_info
print(addTwoNumbs(5,6))
print(display_info("John","MIT"))

import mymodule as m
print(m.addTwoNumbs(4,9))
print(m.display_info("Grace","MIT"))

