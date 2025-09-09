import sys
import time

def lirik_ikhlas():
    lirik = [
        ("Ra kroso aku", 0.1),
        ("Bali ning sandingmu", 0.1),
        ("Bareng tresno liyane", 0.1),
        ("Sing bakal mbok perjuangke", 0.1),
        ("Lan aku ra ngiro", 0.1),
        ("Yen bakal ngene akhire", 0.1),
        ("Kudu berpisah ro kowe", 0.1),
        ("Aku lilo, kowe lungo", 0.1),
        ("Senajan atiku dudu nggo kowe", 0.1),
        ("Tresnamu dudu nggo aku, pamit lungo wae", 0.1),
        ("Tak jogo tresnamu dinggo atiku", 0.1),
        ("Aku merjuangke tresno tulus suci", 0.1),
        ("Lan bakal tak buktekke marang liyane", 0.1),
        ("Aku pantes nyanding kowe", 0.1),
        ("Senajan atiku dudu nggo kowe", 0.1),
        ("Tresnamu dudu nggo aku, pamit lungo wae", 0.1),
        ("Tak jogo tresnamu dinggo atiku", 0.1),
        ("Aku merjuangke tresno tulus suci", 0.1),
        ("Lan bakal tak buktekke marang liyane", 0.1),
        ("Aku pantes nyanding kowe", 0.1),
        ("Tak jogo (tak jogo) tresnamu dinggo atiku (dinggo atiku)", 0.1),
        ("Aku merjuangke tresno tulus suci (tresno tulus lan suci)", 0.1),
        ("Lan bakal tak buktekke (tak buktekke) marang liyane (marang liyane)", 0.1),
        ("Aku pantes nyanding kowe", 0.1),
        ("Sampai tiba waktu kita bertemu lagi", 0.1),
        ("Dalam sebuah rasa yang tak berarti", 0.1),
        ("Entah sampai kapan aku tetap menanti", 0.1),
        ("Rasa cinta yang kau khianati", 0.1),
        ("Rasa cinta yang kau khianati", 0.1),
    ]

    delay = [1.1, 1.3, 1.4, 1.25, 1.2, 1.5, 1.3, 1.1]  
    print("\n=== LIRIK ===")
    time.sleep(3)

    for i, (baris_lagu, delay_char) in enumerate(lirik):
        for char in baris_lagu:
            print(char, end='')
            sys.stdout.flush()
            time.sleep(delay_char)
        time.sleep(delay[i % len(delay)])  # looping delay biar ga error
        print()

    print("\n// Code By Naufal Productions")

lirik_ikhlas()
