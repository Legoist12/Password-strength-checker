import re, sys


weak_password_phrases = ["password","password1","password123","passw0rd","admin","admin123","administrator","login","user","guest","welcome","welcome1","qwerty","qwerty123","asdf","asdfgh","zxcvbn","abc123","123abc","123456","1234567","12345678","123456789","000000","111111","121212","654321","iloveyou","love","letmein","trustno1","monkey","dragon","sunshine","princess","football","baseball","soccer","basketball","hockey","starwars","pokemon","naruto","minecraft","fortnite","roblox","gamer","gaming","hello","hello123","test","test123","default","changeme","temp","temp123","secret","myname","username","user123","birthday","birthdate","password!","password@","password#","summer","summer123","winter","winter123","spring","spring123","autumn","fall123","year2020","year2021","year2022","year2023","year2024","year2025","root","root123","toor","master","master123","access","access123","login123","guest123","welcome123","adminpass","pass123","pass1234","password2024","password2025","abc12345","qazwsx","qazwsx123","loveyou","coolguy","coolgirl"]


def check_password_strength(password: str) -> str:
    total_points: int = 0

    total_points += (0 if len(password) < 8 else (1 if 8 <= len(password) <= 11 else 2))
    total_points += 1 if has_lowercase(password) else 0
    total_points += (1 if has_uppercase(password) else 0)
    total_points += (1 if has_numbers(password) else 0)
    total_points += (1 if has_special(password) else 0)
    total_points -= (2 if has_common_words(password) else 0)

    if total_points <= 0:
        return f"password '{password}' is weak"
    elif 1 <= total_points <= 3:
        return f"password '{password}' is medium"
    else:
        return f"password '{password}' is strong"

def has_uppercase(password: str) -> bool:
    for char in password:
        if char.isupper():
            return True
    return False

def has_lowercase(password: str) -> bool:
    for char in password:
        if char.islower():
            return True
    return False

def has_numbers(password: str) -> bool:
    for char in password:
        if char.isdigit():
            return True
    return False

def has_special(password: str) -> bool:
    regexp = re.compile('[^0-9a-zA-Z]+')
    return regexp.search(password) is not None

def has_common_words(password: str) -> bool:
    for i in range(0, len(password) + 1):
        for j in range(i + 1, len(password) + 1):
            if password[i:j].lower() in weak_password_phrases:
                return True
    return False

def main(password: str) -> None:
    print(check_password_strength(password))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage:", sys.argv[0], "<password>")
    else:
        main(sys.argv[1])