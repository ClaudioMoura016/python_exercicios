equipa1 = int(input("digite os golo do sporting :"))
equipa2 = int(input("digite os golos do benfica :"))

diferença_golos =abs( equipa1 - equipa2)
print("diferença :{}" .format(diferença_golos))
if diferença_golos == 0 :
    print("Empate")
elif diferença_golos in [1,2,3,4]:
    print("partida normal")
else:
     print("goleada")