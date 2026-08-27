heroes = ["abdelali", "ayoub", "lokman"]
print(heroes)
new_hero = input("enter your new hero name:")
heroes.append(new_hero)
the_expelled_hero = input("enter the name of the hero in question:")
heroes.remove(the_expelled_hero)
print(heroes)
print(len(heroes))