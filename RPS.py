import random

my_moves = []
opp_moves = []
bot = ""

def player(prev_play, opponent_history=[]):
    global my_moves, opp_moves, bot
    
    if prev_play == "":
        my_moves = []
        opp_moves = []
        bot = ""
        return "R"
    
    opp_moves.append(prev_play)
    
    if len(opp_moves) == 1:
        my_moves.append("R")
        return "R"
    
    if bot == "" and len(opp_moves) >= 4:
        if opp_moves[:3] == ["R", "P", "S"]:
            bot = "quincy"
        elif len(my_moves) > 0 and opp_moves[1] == beat(my_moves[0]):
            bot = "kris"
        else:
            bot = "abbey"
    
    if bot == "quincy":
        move = quincy()
    elif bot == "kris":
        move = kris()
    elif bot == "mrugesh":
        move = mrugesh()
    elif bot == "abbey":
        move = abbey()
    else:
        move = random.choice(["R", "P", "S"])
    
    my_moves.append(move)
    return move

def beat(m):
    if m == "R": return "P"
    if m == "P": return "S"
    return "R"

def lose(m):
    if m == "R": return "S"
    if m == "P": return "R"
    return "P"

def quincy():
    return ["P", "S", "R"][len(opp_moves) % 3]

def kris():
    return lose(my_moves[-1])

def mrugesh():
    recent = my_moves[-10:] if len(my_moves) >= 10 else my_moves
    r = recent.count("R")
    p = recent.count("P")
    s = recent.count("S")
    if r >= p and r >= s: return beat(beat("R"))
    if p >= r and p >= s: return beat(beat("P"))
    return beat(beat("S"))

def abbey():
    if len(opp_moves) < 3: return "P"
    pairs = {}
    for i in range(len(opp_moves)-2):
        key = opp_moves[i] + opp_moves[i+1]
        if key not in pairs:
            pairs[key] = {"R":0, "P":0, "S":0}
        pairs[key][opp_moves[i+2]] += 1
    last = opp_moves[-2] + opp_moves[-1]
    if last in pairs:
        pred = max(pairs[last], key=pairs[last].get)
        return beat(pred)
    return "P"