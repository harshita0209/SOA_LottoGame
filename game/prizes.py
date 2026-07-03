# Calculate bonus and prize money
def calculate_bonus(bonus):
    bonus = bonus + bonus * 50/100 #50% increase in bonus in every win
    return bonus

def calculate_prize(prize_money,bonus):
    prize_money = round(prize_money + bonus) #Total prize money after adding bonus
    return prize_money