"""
Module: farming_diary
This script simulates a farming diary where different crops (corn and rice) are grown, watered,
and checked for ripeness.
"""

from farm.corn import Corn
from farm.rice import Rice


print("\n\n📝 Day One: Corn")

# 1. Instantiate a corn crop (Bir mısır bitkisi oluştur)
my_corn = Corn()

# 2. Water the corn crop (Mısırı sula)
my_corn.water()

# 3. Print "The corn crop produced ## grains" (Kaç tane ürettiğini yazdır)
print(f"The corn crop produced {my_corn.grains} grains")

# 4. Print "The corn crop is ripe" or "The corn crop is not ripe" (Olgunlaştı mı kontrol et)
if my_corn.ripe():
    print("The corn crop is ripe")
else:
    print("The corn crop is not ripe")

print("\n\n📝 Day Two: Rice")

# 1. Instantiate a rice crop (Bir pirinç bitkisi oluştur)
my_rice = Rice()

# 2. Water the rice crop (Pirinci sula)
my_rice.water()

# 3. Transplant the rice crop (Pirinci şaşırt/taşı)
my_rice.transplant()

# 4. Print "The rice crop produced ## grains"
print(f"The rice crop produced {my_rice.grains} grains")

# 5. Print "The rice crop is ripe" or "The rice crop is not ripe"
if my_rice.ripe():
    print("The rice crop is ripe")
else:
    print("The rice crop is not ripe")
