from datetime import datetime

user_input = input("enter your goal and deadline separated by a colon\n")
input_list = user_input.split(":")

goal = input_list[0]
deadline = input_list[1]

deadline_date = datetime.strptime(deadline, "%d.%m.%Y")
today_date = datetime.today()
time_till = deadline_date - today_date

print(f"Dear user, you have {time_till.days} days remaining to complete {goal}!")