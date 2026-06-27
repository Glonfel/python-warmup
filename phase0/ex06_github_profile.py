import requests

response = requests.get("https://api.github.com/users/Glonfel")
data = response.json()
print(f"Your user is: {data['login']}, and you have: {data['followers']} followers, and your bio is: {data['bio']}")