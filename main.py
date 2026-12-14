from animal import Animal, Cat, Dog

my_cat = Cat("Fluffy")
my_dog = Dog("Rex")


neighbor_dog = Dog("Chilly")

my_dog.sees(my_cat)
my_dog.sees(neighbor_dog)

my_cat.sees(my_dog)
my_cat.sees(neighbor_dog)