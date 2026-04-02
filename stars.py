
class Stars:

    def __init__(self):
        pass

    def stars_1(self):
        for j in range(10):
            for i in range(10):
                if j % 2 == 0 : print ("* ", end=' ')
                else:
                    print(" *",end=' ')
            print("\n")



    def stars_2(self):
        for j in range(8):
            for i in range((j // 2) *2+2):
                print ("*",end=' ')
            print("\n")

    def stars_3(self):
        for j in range(6):
            for i in range(j+1):
                print("*",end=' ')
            print("\n")



stars=Stars()
stars.stars_3()


