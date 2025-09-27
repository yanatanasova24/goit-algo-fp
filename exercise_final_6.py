# Adjusting the code to use a dictionary for items instead of a list of tuples.

# Define the items with their cost and calorie value.
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


# Greedy approach
def greedy_algorithm(items, budget):
    total_calories = 0
    remaining_budget = budget
    chosen_items = []

    # порахувати вартість калорії в кожному продукті і відсортувати
    sorted_items = sorted(items.items(), key=lambda x: x[1]["calories"]/x[1]["cost"], reverse=True)

    for item, details in sorted_items:
        # чи влазить в бюджет
        if details["cost"] <= remaining_budget:
            chosen_items.append(item)
            # відняти вартість від бюджету
            remaining_budget -= details["cost"]
            # додати калорії
            total_calories += details["calories"]

    return total_calories, budget - remaining_budget, chosen_items


# Dynamic Programming approach
def dynamic_programming(items, budget):
    item_names = list(items.keys())

    # Create a DP table where rows represent up to the i-th item and columns represent budget
    dp_table = [[0 for x in range(budget + 1)] for y in range(len(items) + 1)]

    for i in range(1, len(items) + 1):
        for b in range(1, budget + 1):
            # поточна страва
            item = items[item_names[i-1]]
            cost = item["cost"]
            calories = item["calories"]
            # якщо влазить
            if cost <= b:
                dp_table[i][b] = max(dp_table[i-1][b], dp_table[i-1][b-cost] + calories)
            else:
                dp_table[i][b] = dp_table[i-1][b]

    # відновлення вибраних страв
    chosen_items = []
    b = budget
    for i in range(len(items), 0, -1):
        if dp_table[i][b] != dp_table[i-1][b]:
            chosen_items.append(item_names[i-1])
            b -= items[item_names[i-1]]["cost"]

    return dp_table[len(items)][budget], budget - b, chosen_items


if __name__ == '__main__':
    # Execute both algorithms
    budget = 100

    greedy_result = greedy_algorithm(items, budget)
    dp_result = dynamic_programming(items, budget)

    print("Greedy:", greedy_result, "DP:", dp_result)
