import random

def load_words(path):
    words = set()
    try:
        with open(path,"r",encoding="utf-8",errors="ignore") as f:
            for line in f:
                words.add(line.strip().lower())
    except FileNotFoundError:
        print("Word file not found:",path)
    return words
vow = "aeiou"
con = "bcdfghjklmnpqrstvwxyz"
s_num = [1,2,3,4,5,6,7,8,9,10]
l_num = [25,50,75,100]

def target_num():
    return random.randint(100,999)
def six_nums():
    nums = s_num+l_num
    return random.sample(nums,6)
def num_difference(target,guess): #The diffrence from the user's answer to the target number
    return abs(target-guess)
def calculate_num_score(target,guess):
    dif=num_difference(target,guess)
    return max(0,100-dif//10)
def split_expression(exp_input): #Split the user's input, in order to calculate the answer correctly
    parts = []
    digits = ""
    for char in exp_input + " ":
        if char in "0123456789":
            digits += char
        else:
            if digits != "":
                parts.append(int(digits))
                digits = ""
            if char in "+-*/()":
                parts.append(char)
            elif char != " ":
                raise ValueError("This character is not allowed: " + char)
    return parts
def check_numbers_used(parts, numbers): #Check that only the given numbers are used, each at most once.
    available = numbers.copy()
    for part in parts:
        if isinstance(part, int):
            if part not in available:
                raise ValueError(str(part) + " is not available")
            available.remove(part)
def calculate(a, operator, b): #Return the result of one operation, if the game rules allow it.
    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    else:
        # Division is only allowed when there is no remainder.
        if a % b != 0:
            raise ValueError(str(a) + " / " + str(b) + " is not exact")
        result = a // b
    if result <= 0:
        raise ValueError("Every result must be a positive number")
    return result
def read_value(parts):
    if len(parts) == 0:
        raise ValueError("The expression is not complete")
    part = parts.pop(0)
    if isinstance(part, int):
        return part
    if part == "(": #Check if there's a open bracket and a close bracket
        result = read_plus_minus(parts)
        if len(parts) == 0 or parts.pop(0) != ")":
            raise ValueError("A closing bracket is missing")
        return result
    raise ValueError("A number is missing before " + part)

def read_times_divide(parts):
    result = read_value(parts)
    while len(parts) > 0 and (parts[0] == "*" or parts[0] == "/"):
        operator = parts.pop(0)
        result = calculate(result, operator, read_value(parts))
    return result
def read_plus_minus(parts):
    result = read_times_divide(parts)
    while len(parts) > 0 and (parts[0] == "+" or parts[0] == "-"):
        operator = parts.pop(0)
        result = calculate(result, operator, read_times_divide(parts))
    return result

def guess_numbers_round(exp_input, numbers): #Process the result of calculation from the input expression
    try:
        parts = split_expression(exp_input)
        check_numbers_used(parts, numbers)
        guess = read_plus_minus(parts)
        if len(parts) > 0:
            raise ValueError("The expression is not written correctly")
        return guess
    except ValueError as error:
        # Show what is wrong instead of crashing.
        print("Invalid expression:", error)
        return None

def numbers_round(numbers,target):
    print("NUMBERS ROUND")
    numbers = six_nums()
    target = target_num()
    print("There are six numbers:"+numbers)
    print("target number"+target)
    print("Build an expression using+,-,*and /.")
    expression = input("your expression: ").strip()
    difference=num_difference(target,guess)
    num_score=calculate_num_score(target,guess)
    print("Your result:"+guess)
    print("Distance from target:"+difference)
    print("Numbers-round score:"+num_score+"/100")


def draw_letters():
    letters=[]
    for i in range(10):
        choice=input("Letter"+(i+1)+"/10 - choose vowel(v) or consonant(c):").strip().lower()
        if choice in ("v","vowel"):
            letters. append(random.choice(vow))
            break
        elif choice in("c","consonant"):
            letters.append(random.choice(con))
            break
        else:
            print("Invalid choice. Please type "v" or "c".")
    return letters
def letter_counts(letters): #Put the ten letters in t oa dictionary
    counts = {}
    for letter in letters:
        counts[letter] = counts.get(letter,0) + 1
    return counts
def can_build(w,counts): #Check if the user's input can spell from the ten letters
    user_counts = {}
    for letter in w.lower():
        user_counts[letter] = user_counts.get(letter,0)+1
    for letter, n in user_counts.items():
        if counts.get(letter,0) < n:
            return False
    return True
def longest_buildable_word(counts,word_set): #Find the logest word that can be built from words.txt
    best = ""
    for word in word_set:
        if len(word) > len(best) and can_build(w,counts):
            best=word
    return best
def letters_score(longest_len, player_len):
    return max(0, min(100, 100 - (longest_len - player_len) * 10))

def letters_round(word_set):
    print("LETTERS ROUND")
    letters = draw_letters()
    print("Your letters:", " ".join(letters))
    counts = letter_counts(letters)

    word = input("Your word: ").strip().lower()
    if word not in word_set:
        print("That is not a valid English word.")
        player_len = 0
    elif not can_build(word, counts):
        print("You cannot build that word from your letters.")
        player_len = 0
    else:
        print("Valid word!")
        player_len = len(word)

    best = longest_buildable_word(counts, word_set)
    print("Longest possible word:", best, f"({len(best)} letters)")
    let_score = letters_score(len(best), player_len)
    print("Letters-round score:", let_score, "/100")
    return let_score

if __name__ == "__main__":
    print("WELCOME TO DES CHIFFRES ET DES LETTRES")
    word_set = load_words("words.txt")
    num_score = numbers_round()
    let_score = letters_round(word_set)
    total_score = num_score + let_score
    print("Numbers round:", num_score, "/100")
    print("Letters round:", let_score, "/100")
    print("Total score:", total_score, "/200")
    print("Thank you for playing!")

