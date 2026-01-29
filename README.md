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

The ownership numbers and the projected points

## Limitations

## Potential Improvements

*calculated at https://www.calculatorsoup.com/calculators/discretemathematics/combinations.php?n=527&r=26&action=solve