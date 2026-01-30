# Mathematical Optimisation for Supercoach Lineup

## Abstract

This year, I didn't have time to do a deep dive into NRL player stats and matchups in order to figure out my lineup.

And with 527 players to choose from, and only 26 available spots that leaves only 77,482,010,631,304,653,533,735,471,413,136,468,152,404,192* possible combinations.

Instead I decided to use Integer Optimisation to craft my lineup, trying to maximise for a certain statistic within the budget and position constraints

## Data
The Supercoach app has a comprehensive dataset for all of the players, including their stats, opponents, projections etc.

To export these into a format I could use, I had to use Inspect Element and find the JSON file that populates their website.

![alt text](<assets/supercoach_inspect.png>)


## Optimal Statistic

After cleaning the data, we then need to choose a statistic to optimise for. I ran a similar experiment with my EPL lineup last season, using the 3 week average projected points provided by Supercoach - this led to me losing every matchup by over 50 points, with some players who weren't even starting but somehow had high projected projected points.

To deal with this, I decided to incorporate the number of owners of a player as part of the statistic, which would thus inject some common sense into this model rather than trusting the Supercoach predictions.

The ownership numbers and the projected points are on different scales, so they first had to be scaled down to between 0 and 1.

This model then uses a 50/50 weighting between the two stats, so the average of these two numbers forms our statistic (between 0 and 1) to optimise for each player

## Model Setup

This problem closely resembles the archetypal knapsack problem in optimisation, and is actually fairly simple to implement.

### Parameters

- $i$: set of players $i$ from 1 to 527
- $p$: set of positions (HOK, FLB, HFB, 2RF, 5/8, FRF, CTW)
- $P_{i,p}$: position -- 1 if player $i$ is position $p$, 0 if not
- $C_i$: cost for player $i$
- $S_i$: optimal statistic for player $i$
- $NumP_p$: number of players allowed for each position
- $Budget$: maximum squad cost = $11,950,000
- $SquadSize$: maximum number of players = 26

### Decision Variables
 
- $x_i$ = 1 if player $i$ is selected, 0 if not

### Objective Function

- Maximise $\sum_{i}{x_i*S_i}$

### Constraints

- Budget:
     $\sum_{i}{x_i*C_i} \leq Budget$

- Positions: $NumP_p \leq \sum_{i}{x_i * P_{i,p}} \leq NumP_p + 1$ for all $p$

    Note: this setup allows for the flex condition, where an extra player of any position can be chosen since the individual position constraints only add to 25. 
- Squad size: $\sum_{i}{x_i} = SquadSize$

## Results

Running this model yields the following result:
```
--------HOK-------
Reed Mahoney
Brandon Smith

--------FLB-------
Keano Kini
Sua Fa'alogo
Scott Drinkwater

--------HFB-------
Ethan Sanders
Nathan Cleary

--------2RF-------
Ativalu Lisati
Trey Mooney
Jesse Colquhoun
Toby Couchman
David Fifita
Cooper Bai

--------5/8-------
Cameron Munster
Jonah Pezet

--------FRF-------
Payne Haas
Thomas Flegler
Taniela Paseka
Keaon Koloamatangi

--------CTW-------
Herbie Farnworth
Tom Chester
Brian To'o
David Fale
Setu Tu
Latrell Mitchell
Heamasi Makasini

Max weighted score of: 12.12
For Total cost 11931800
```


## Limitations

- There is still a heavy reliance on numbers provided by Supercoach alone, whose projections are generally quite inaccurate. Out of the vast number of statistics out there, we are only using two in order to assess player quality
- There is no way (yet) to prioritse players in the starting lineup - going for higher value players in order to sacrifice the quality of your bench could be a legitimate strategy, but this model weights all slots in the squad equally
- Only a one time analysis at the start of the season, and not immediately obvious how you would use this continually

## Potential Improvements

- A machine learning algorithm to create our own matchup based predicted point scores
- Advanced API/scraping to automate data ingestion from the Supercoach website
- A system to run this model (or some variation) each week to optimise your lineup continuously
- A codebase refactor to be more productionised


*calculated at https://www.calculatorsoup.com/calculators/discretemathematics/combinations.php?n=527&r=26&action=solve