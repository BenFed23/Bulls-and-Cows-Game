import random
random.seed(1)

def factorial(n: int) -> int:
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res
def perm_count(n, k):
    result = 1
    for i in range(k):
        result *= (n - i)
    return result
def generate_unique_digit_strings(num_digits:int = 4, vocabulary: str = "123456789"):
    candidates = []
    seen = set()
    list_of_vocabulary = list(vocabulary)
    total_options = perm_count(len(vocabulary), num_digits)

    while len(candidates) < total_options:
        available_chars = list_of_vocabulary.copy()
        random_code = ""

        for _ in range(num_digits):
            chosen = random.choice(available_chars)
            random_code += chosen
            available_chars.remove(chosen)

        if random_code not in seen:
            seen.add(random_code)
            candidates.append(random_code)
    return candidates
def test_generate_unique_digit_strings():

    valid_values = True
    valid_length = True
    no_duplicates = True
    valid_code = True

    # valid_values - checking if the function is returning expected values for different inputs
    # valid_length - checking if the function is returning expected number of values for different inputs
    # no_duplicates - checking if the function is returning a list with no duplicates
    # valid_code - checking if the function is returning a list with valid codes

    # example 1 -default

    result = generate_unique_digit_strings()  # no input
    expected_sublist = {'1234', '1235', '1236', '1237', '1238'}
    if not expected_sublist.issubset(set(result)):
        valid_values = False
    if len(result) != 3024:
        valid_length = False
    for code in result:
        if result.count(code) > 1:
            no_duplicates = False
        if set(code) != 4:
            valid_code = False

    # example 2 - standart case
    result = generate_unique_digit_strings(3, "1234")
    expected_list = {"123", "124", "132", "134", "142", "143", "213", "214", "231", "234", "241", "243", "312",
                     "314","321", "324", "341", "342", "412", "413", "421", "423", "431", "432"}
    if not expected_list.issubset(set(result)):
        valid_values = False
    if len(result) != 24:
        valid_length = False
    if len(result) != len(set(result)):
        no_duplicates = False
        valid_code = True
    for code in result:
            if len(set(code)) != 3:
                valid_code = False

    # example 3 - vocabulary is chars
    result = generate_unique_digit_strings(3, "@#*$&%")
    expected_sublist = {'*#$', '*@$', '#$@', '#@$', '#@*', '#$*', '@#*', '*@#', '*$#', '$*#', '@*#', '*$@', '$@#',
                        '#*$','@$*', '*#@', '$@*', '$#*', '@*$', '#*@', '@#$', '$*@', '@$#', '$#@'}
    if not expected_sublist.issubset(set(result)):
        valid_values = False
    if len(result) != 120:
        valid_length = False
    if len(result) != len(set(result)):
        no_duplicates = False
    valid_code = True
    for code in result:
        if len(set(code)) != 3:
            valid_code = False

    if valid_values:
        print("test_generate_unique_digit_strings: test 1 successful")
    else:
        print("test_generate_unique_digit_strings: test 1 failed")

    if valid_length:
        print("test_generate_unique_digit_strings: test 2 successful")
    else:
        print("test_generate_unique_digit_strings: test 2 failed")

    if no_duplicates:
        print("test_generate_unique_digit_strings: test 3 successful")
    else:
        print("test_generate_unique_digit_strings: test 3 failed")
    if valid_code:
        print("test_generate_unique_digit_strings: test 4 successful")
    else:
        print("test_generate_unique_digit_strings: test 4 failed")
def evaluate(guess: str, secret: str) -> tuple:
    bulls = 0
    cows = 0
    if guess == secret:
        return len(guess), 0
    else:
        for digit in range(len(guess)):
            if guess[digit] == secret[digit]:
                bulls += 1
            elif guess[digit] in secret:
                cows += 1
    return bulls, cows
def test_evaluate():
    #correct guess
    test_guess="1234"
    test_secret="1234"
    result=evaluate(test_guess,test_secret)
    if result!=(4,0):
        print("test_evaluate: test 1 failed")
    else:
        print("test_evaluate: test 1 successful")

    #no digit is correct
    test_guess = "1234"
    test_secret = "4567"
    result=evaluate(test_guess,test_secret)
    if result!=(0,0):
        print("test_evaluate: test 2 failed")
    else:
        print("test_evaluate: test 2 successful")

# some digits are correct but not in the right order
    test_guess = "1234"
    test_secret = "5126"
    result = evaluate(test_guess, test_secret)
    if result != (0, 2):
        print("test_evaluate: test 3 failed")
    else:
        print("test_evaluate: test 3 successful")

    # all digits are correct but not in the right order
    test_guess = "1234"
    test_secret = "4132"
    result = evaluate(test_guess, test_secret)
    if result != (0, 4):
        print("test_evaluate: test 4 failed")
    else:
        print("test_evaluate: test 4 successful")

    #the correct digits are in the right order the other digits are incorrect

    test_guess = "1234"
    test_secret = "1537"
    result = evaluate(test_guess, test_secret)
    if result != (0, 2):
        print("test_evaluate: test 5 failed")
    else:
        print("test_evaluate: test 5 successful")
def filter_candidates(candidates: list, guess: str, feedback: tuple) -> list:
    filter_lst = []
    # if there are no right digits at all
    if feedback[0]==0 and feedback[1]  == 0:
        for code in candidates:
            legit = True
            for dig in code:
                if dig in guess:
                    legit = False
                    break
            if legit:
                filter_lst.append(code)
        return filter_lst

    # if there are some right digits
    else:
        for code in candidates:
            if evaluate(code,guess)==feedback:
                filter_lst.append(code)
        return filter_lst
def test_filter_candidates():

    #feed back is (0,0) - no digit is correct
    candidates_test=["123","413","675","384","657","321"]
    result= filter_candidates(candidates_test, "123",(0,0))
    if result!=["675","657"]:
        print("test_filter_candidates: test 1 failed")
    else:
        print("test_filter_candidates: test 1 successful")

    candidates_test=["123","413","321","654"]
    result= filter_candidates(candidates_test, "789",(0,0))
    if result!=["123","413","321","654"]:
        print("test_filter_candidates: test 2 failed")
    else:
        print("test_filter_candidates: test 2 successful")

    #guess is "1234"
    #correct guess is "4231"
    candidates_test=["1234","3456","4231","1243","1324","3214","5634","1235","1432","1342","1254"]
    result=filter_candidates(candidates_test,"1234",(2,2))
    if result!=["1324","3214","1432"]:
        print("test_filter_candidates: test 3 failed")
    else:
        print("test_filter_candidates: test 3 successful")

    #no bulls, 2 cows
    #currect guess is "5427"
    candidates_test=["1234","5427","1257","1324","1567","6257","2357","5736","5234"]
    result=filter_candidates(candidates_test,"1234",(0,2))
    print(result)
    if result!=["5427","2357"]:
        print("test_filter_candidates: test 4 failed")
    else:
        print("test_filter_candidates: test 4 successful")
def check_secret(candidates:list,secret:str)->bool: #we check if the secret is valid
    if secret in candidates:
        return True
    return False
def test_check_secret():
    #test 1 - secret is in candidates
    candidates_test=["1234","4567","8971","8745"]
    secret="1234"
    result=check_secret(candidates_test,secret)
    if not result:
        print("test_check_candidates: test 1 failed")
    else:
        print("test_check_candidates: test 1 successful")
    #test 2 - secret is invalid
    candidates_test=["1234","4567","8971","8745"]
    secret="123"
    result=check_secret(candidates_test,secret)
    if result!=False:
        print("test_check_candidates: test 2 successful")
    #test 2 - secret is not in candidates
    candidates_test=["1234","4567","8971","8745"]
    secret="4987"
    result=check_secret(candidates_test,secret)
    if result!=False:
        print("test_check_candidates: test 2 successful")
def get_candidates(candidates:list,strategy:str="first")->str:
    next_guess=None
    if strategy == "first":
        next_guess = candidates[0]
    elif strategy == "random":
        print("picking random code: ")
        next_guess= random.choice(candidates)
    else:
        next_guess=get_best_knuth_guess(candidates)
    return next_guess
def get_best_knuth_guess(candidates: list) -> str:
    evaluate_list = []
    for code_c in candidates:
        shows_dict = {}
        for code_s in candidates:
            score = str(evaluate(code_c, code_s))
            if score in shows_dict:
                shows_dict[score][0] += 1
            else:
                shows_dict[score] = [1, code_s]
        max_count = max([value[0] for value in shows_dict.values()])
        evaluate_list.append((max_count, code_c))
    result = min(evaluate_list)
    return result[1]
def test_get_candidates():
    # strategy is "first"
    test_candidates = ["1234", "5678", "2345", "4567"]
    test_strategy = "first"
    result = get_candidates(test_candidates, test_strategy)
    if result != "1234":
        print("test_get_candidates: test 1 failed")
    else:
        print("test_get_candidates: test 1 successful")

    # strategy is "random"
    test_candidates = ["1234", "5678", "2345", "4567"]
    test_strategy = "random"
    result = get_candidates(test_candidates, test_strategy)
    if result not in test_candidates:
        print("test_get_candidates: test 2 failed")
    else:
        print("test_get_candidates: test 1 successful")

    # strategy is "knuth"
def play_game(candidates, guess, secret, strategy):
    num_of_guesses = 1
    feedback = evaluate(guess, secret)

    while feedback != (len(secret), 0) and len(candidates) > 1:
        candidates = filter_candidates(candidates, guess, feedback)
        guess = get_candidates(candidates, strategy)
        feedback = evaluate(guess, secret)
        num_of_guesses += 1

    ##### end of game #####
    print("Game ended after", num_of_guesses, "guesses.")
    if feedback == (len(secret), 0):
        print("Correct guess:", guess)
    elif len(candidates) == 1:
        print("only one left"
              "")
        print("Game ended after", num_of_guesses, "guesses.")
        print("Correct guess:", candidates[0])
################################# SETUP #################################

while True:
    vocabulary = input("Enter legal characters/digits: ")
    if vocabulary == "":
        vocabulary = "123456789"

    if len(set(vocabulary)) < 4:
        print("ERROR: REQUESTED VOCABULARY SHOULD BE LONGER")
    else:
        break

while True:
    num_digits = input("Enter the desired length: ")
    if num_digits =="":
        num_digits = 4
    else:
        try:
            num_digits = int(num_digits)
        except ValueError:
            print("ERROR: Please enter a valid number.")
            continue

    if num_digits < 3 or num_digits >= len(vocabulary):
        print("ERROR: INVALID REQUESTED LENGTH")
    else:
        break
strategy = input("Choose strategy: first / random: ")
if strategy!="first" or strategy!="random" or strategy!="knuth":
    strategy="first"
candidates =generate_unique_digit_strings(num_digits, vocabulary)
guess = get_candidates(candidates, strategy)

while True:
    secret = input("Choose LEGAL secret code: ")
    if secret == "":
        secret = None
    if not check_secret(candidates,secret):
        print("Invalid input, please choose LEGAL secret code ")
    else:
        break

feedback = evaluate(guess, secret)
# Validate
if len(secret) != num_digits or any(c not in vocabulary for c in secret) or len(set(secret)) != len(secret):
    print("Invalid secret code!")
    exit()

##########################################################################

play_game(candidates,guess,secret,strategy)

################################# tests ####################################
print("\n\n\n")
print ("##############TESTS###################")
print(test_generate_unique_digit_strings())
print(test_evaluate())
print(test_filter_candidates())
print(test_check_secret())
print(test_get_candidates())



