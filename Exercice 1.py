# but : affichage d'une table de multiplication

#programmetableDeMultiplication


val = 0

while val <1 or val >9 :
	val = int(input("Entrez un nombre entier = "))

k = 1

for k in range (1, 11) :
	print(val, "*", k,  "=", (val*k))
