import pandas as pd
import numpy as np

with open("data/input/nrl.json") as f:
    df = pd.read_json(f)

# Extract all stats from json strings
player_df = df.copy()

# Remove from lists and normalise
stats_list = [x[0] for x in player_df["player_stats"]]
stats_df = pd.json_normalize(stats_list)

pos_list = [x[0] for x in player_df["positions"]]
pos_df = pd.json_normalize(pos_list)
pos_df.rename(columns={"position": "player_position"}, inplace=True)

status_df = pd.json_normalize(player_df["played_status"])
status_df.rename(columns={"status": "irl_status"}, inplace=True)

team_df = pd.json_normalize(player_df["team"])
team_df.drop(columns="id", inplace=True)

# Join back together
player_df = player_df.drop(
    columns=["player_stats", "positions", "played_status", "team"]
)
full_df = player_df.join(stats_df).join(pos_df).join(status_df).join(team_df)

# Add full name
full_df["full_name"] = np.where(
    full_df["first_name"] == "",
    full_df["last_name"],
    full_df["first_name"] + " " + full_df["last_name"],
)

full_df.to_csv("data/output/raw_nrl_player.csv", index=False)