import gurobipy as gp
import pandas as pd

df = pd.read_csv("data/output/clean_nrl_player.csv")
df = df.sort_values("player_position")

# Set up data
stat = "weighted score between "
num_players = len(df)
player_names = df["full_name"]
player_prices = df["price"]
player_stats = df["stat"]
player_position = df["player_position"]

total_budget = 11950000
max_dict = {'HOK': 2, 'FLB': 2, 'HFB': 2, '2RF': 6, '5/8': 2, 'FRF': 4, 'CTW': 7}
max_players = 26

# Set up model and variables
m = gp.Model("supercoach_nrl")
x = m.addVars(num_players, vtype=gp.GRB.BINARY, name="x")

# Objective
m.setObjective(
    gp.quicksum(x[i] * player_stats[i] for i in range(num_players)),
    sense=gp.GRB.MAXIMIZE,
)

# Constraints
# Budget
m.addConstr(
    gp.quicksum(x[i] * player_prices[i] for i in range(num_players)) <= total_budget
)

# this first constraint allows for the flex - if 2 hookers are allowed, then we can pick a max of 3
# however the existence of the total players constraint means only one position is allowed to go over
# hence the flex
for k, v in max_dict.items():
    m.addConstr(
        gp.quicksum(x[i] for i in range(num_players) if player_position[i] == k) <= v + 1
    )

# then the min number for each position
for k, v in max_dict.items():
    m.addConstr(
        gp.quicksum(x[i] for i in range(num_players) if player_position[i] == k) >= v
    )

# total players - this will include the flex
m.addConstr(
    gp.quicksum(x[i] for i in range(num_players)) == max_players
)

# solve and return
m.optimize()

price = 0
num = 0
for pos in max_dict.keys():
    print(f"\n--------{pos}-------")
    for i in range(num_players):
        if x[i].X > 0.5 and player_position[i] == pos:
            print(f"{player_names[i]}")
            price += player_prices[i]

print(f"\nMax {stat} of: {round(m.ObjVal,2)}")
print(f"For Total cost {price}")