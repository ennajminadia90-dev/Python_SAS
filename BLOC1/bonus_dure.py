
durée_en_s = 3725

heures = durée_en_s // 3600
reste = durée_en_s % 3600

minutes = reste // 60
secondes = reste % 60

print(heures, "h", minutes, "min", secondes, "s")
