weights = {
    "performance" : 20,
    "comfort" : 40,
    "practicality" : 40
}

max_recommendations = 2

if sum(weights.values()) == 0:
    for feature in weights:
        weights[feature] = 1

top_weight = max(weights.values())
top_features = []
for feature, weight in weights.items():
    if weight == top_weight:
        top_features.append(feature)

bmw_m5 = {
    "name" : "BMW M5",
    "performance" : 9,
    "comfort" : 7,
    "practicality" : 9
}

rollsroyce_ghost = {
    "name" : "Rolls Royce Ghost",
    "performance" : 5,
    "comfort" : 10,
    "practicality" : 9
}

audi_a8 = {
    "name" : "Audi A8",
    "performance" : 7,
    "comfort" : 9,
    "practicality" : 8
}

mercedes_s63 = {
    "name" : "Mercedes Benz S63",
    "performance": 7,
    "comfort" : 8,
    "practicality" : 9
}

cars = [bmw_m5, rollsroyce_ghost, audi_a8, mercedes_s63]

def get_minimum(feature):
    while True:
        try:
            minimum = int(input(f"What is your bare minimum in terms of {feature}? [0-10] \n"))
            if 0 <= minimum <=10:
                return minimum
            else:
                print("Please try again. [0-10]")
        except ValueError:
            print("Invalid Input.")

minimums = {}

for feature in weights:
    minimums[feature] = get_minimum(feature)

weights_total = sum(weights.values())

eligible_cars = []
for car in cars:
    total_initial = 0
    is_eligible = True

    for feature, minimum in minimums.items():
        if car[feature] < minimum:
            is_eligible = False
            break

    if is_eligible:
        for feature, weight in weights.items():
            total_initial += car[feature] * weight
        score = total_initial / weights_total
        temp = 0 
        for feature in top_features:
            temp += car[feature]
        tie_breaker = temp / len(top_features)
        eligible_cars.append((car, score, tie_breaker))

def get_score(candidate):
    return (candidate[1], candidate[2])
eligible_cars.sort(key=get_score, reverse=True)

display_limit = max_recommendations

while len(eligible_cars) > display_limit:
    last_recommended = eligible_cars[display_limit - 1]
    next_candidate = eligible_cars[display_limit]
    if (get_score(last_recommended) == get_score(next_candidate)):
        display_limit += 1
    else:
        break

for car, score, tie_breaker in eligible_cars[:display_limit]:
    print(f"{car["name"]} | Match Score: {score:,.2f}/10")

if not eligible_cars:
    print("Sorry, no cars with your wants and needs are available.")