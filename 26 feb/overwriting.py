class c1:
    def speak(self):
        print("can speak")

class c2(c1):
    def speak(self):
        print("will speak")      
c=c2()
c.speak()         