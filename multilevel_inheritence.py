class app:
    def __init__(self,version,a_dp):
        self.version=version
        self.a_dp= a_dp
    def display(self):
        print(self.version,self.a_dp)
class whatsapp(app):
    def __init__(self,version,a_dp,a_story):
        super().__init__(version,a_dp)
        self.a_story=a_story
    def display_1(self):
        super().display()
        print(self.a_story)
class meta_whatsapp(whatsapp):
    def __init__(self,version,a_dp,a_story,payment):
        super().__init__(version,a_dp,a_story)
        self.payment=payment
    def display(self):
        super().display_1()
        print(self.payment)
obj1= meta_whatsapp(11,'dpadded','storyadded','paymentdone')
obj1.display_3()
