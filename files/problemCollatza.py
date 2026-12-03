def hipotezaCollatza():
    liczba = int(input("Podaj liczbę żeby przetestować: "))
    iloscPrzejsc = 0

    while (liczba!=1):
        iloscPrzejsc += 1
        if(liczba%2==0):
           liczba = liczba//2
           print(liczba)

        elif(liczba%2!=1):
           liczba = liczba//2
           print(liczba)

        else:
           liczba = 3 * liczba + 1
           print(liczba)


    print("ilosc przejsc: ", iloscPrzejsc)

hipotezaCollatza()
