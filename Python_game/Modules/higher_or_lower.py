import data
import random



def format_data():
    account_name = account_a["name"]
    account_descr = account_a["description"]
    account_country = account_a["country"]
    return f"{account_name}, a {account_descr}, from {account_country}"



account_a = random.choice(data)
account_b = random.choice(data)
if account_a == account_b:
    account_b = random.choice(data)


print(f"Compare A: {format_data(account_a)}.")
print(f"Compare B: {format_data(account_b)}.")


guess = input("Who has more followers? Type 'A' or 'B': ").lower()


print("\n" * 20)


a_follower_count = account_a["follower_count"]
b_follower_count = account_b["follower_count"]

is_correct = check_answer(guess, a_follower_count, b_follower_count)

if is_correct:
    score += 1
    print(f"You're right! Current score {score}.")
else:
    print(f"Sorry, that's wrong. Final score: {score}.")