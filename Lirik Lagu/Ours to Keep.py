import sys
import time

def jalanin_lirik():

    lirik = [
        ("Do you ever feel the need to", 0.09, 1.0),
        ("get away from me?", 0.09, 0.01),
        ("Do I bore you?", 0.07, 3.0),
        ("Or do you want to", 0.08, 0.05),
        ("Take me from this crowded place to", 0.07, 1.0),
        ("Somewhere we can find some peace?", 0.07, 3.0),
        ("And the world is ours", 0.08, 1.0),
        ("to keep...", 0.07, 5.0),
    ]
    

    print("\n=== Ours to Keep ===\n")
    time.sleep(1)

    for baris_lagu, delay_karakter, delay_baris in lirik:
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)

        time.sleep(1)
        print('')


jalanin_lirik()    
# made : Raptama Yahya Purba
print("\n // code by Raptama Yahya Purba //")        
    