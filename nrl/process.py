import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("data/output/raw_nrl_player.csv")

# first pull out the key columns
required_cols = ["id", "full_name", "player_position", "name", "price"]

# Stats can be ["ownr, pavg3, ppc3, ppcs, ppts1/2/3", "ownr"]

# then the stats that we want to work with
stats = df[["ownr", "pavg3"]]

# since number of owners and projected points are on completely different scales, we need to normalise them first
scaler = MinMaxScaler()
stats_scaled = pd.DataFrame(scaler.fit_transform(stats), columns=stats.columns)

# set a weighting for how we want to prioritise
weighting_for_owners = 0.5
stat = (weighting_for_owners * stats_scaled["ownr"]) + (1 - weighting_for_owners) * stats_scaled["pavg3"]
stat.name = "stat"

# join back
trimmed_df = df[required_cols].join(stat)
trimmed_df.to_csv("data/output/clean_nrl_player.csv", index=False)
