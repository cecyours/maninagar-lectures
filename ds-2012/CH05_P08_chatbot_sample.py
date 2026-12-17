
def tokens(text):
    t = text.lower()
    for ch in ".,!?":
        t = t.replace(ch, " ")
    stop = {"a", "an", "the", "to", "and", "is", "it", "with", "this", "i"}
    return [w for w in t.split() if w not in stop]

INTENTS = {
 "hours": {"open", "close", "hours", "time", "sunday"},
 "price": {"price", "much", "cost", "mug", "shipping"},
 "reset": {"reset", "password", "login", "sign"},
}

REPLIES = {
 "hours": "Lumen Desk is open 10:00 to 18:00, Tuesday to Sunday.",
 "price": "Mugs are 249 rupees. The cloth kit is 499 rupees.",
 "reset": "Use the Reset link on the sign-in page. Never share your password.",
}
FALLBACK = "I can help with hours, prices, or a password reset."


def intent(text):
    toks = tokens(text)
    # scores = {name: len(toks & words) for name, words in INTENTS.items()}
    scores = {name: len(set(toks) & words) for name, words in INTENTS.items()}

    # print(scores)
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return None
    return best



for line in ["When do you open?", "Mug price please", "reset password","Tell me a joke","i forget my password"]:
    intent_value = intent(line)
    print(intent_value,line)
    if intent_value:
        print(REPLIES[intent_value])
    else:
        print(FALLBACK)
    print("==========> ")



    