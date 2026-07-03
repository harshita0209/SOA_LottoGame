import random
from .prizes import calculate_prize,calculate_bonus
from .validation import validate_input
class LottoGame:
    def __init__(self):
        self.prize_money = 0
        self.bonus = 10
        self.round = 0
    
    def get_user_input(self):
        return input("Enter your number between (1-6) - ")
    
    def play_game(self):
        while self.round < 6:
            sys_num = self.generate_number()
            user_num = self.get_user_input()
            input_status=validate_input(user_num)
            if input_status == False:
                continue
            user_guess=self.check_user_guess(user_num,sys_num,self.prize_money)
            if user_guess == True:
                self.round+=1
                self.prize_money=calculate_prize(self.prize_money,self.bonus)
                self.bonus = calculate_bonus(self.bonus)
                print(f"You won this Round {self.round} and your total prize money is Euro: {self.prize_money}" )
    
    def play_again(self):
        while True:
            play_again = input("Do you want to play game again, enter yes/no - ")
            if play_again.lower() == "yes":
                # if yes then start the game again and set prize money to 0 & bonus 10
                self.round=0
                self.prize_money=0
                self.bonus = 10
                return True
            elif play_again.lower() == "no":
                print("Thanks for playing!")
                # if no then exit the game 
                exit()
            else:
                print("Invalid input, enter yes or no")
    
    def check_user_guess(self,user_num,sys_num,prize_money):
        # Check if system generated number is same as user input
        if sys_num == int(user_num):
            return True
        else:
            print("Game over! Number don't match")
            print("Your total prize money is Euro :", prize_money)
            self.play_again()
       
    def generate_number(self):
        sys_number=random.randint(1,6)
        # print("System generated number - ",sys_number)
        return sys_number
