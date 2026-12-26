# Car Finder

**v0.1** · Python command-line application using Standard library only

Car Finder recommends cars that meet a driver's minimum requirements, then ranks them by performance, comfort and practicality.

A driver might value comfort most on long trips and still insist on a performance rating of at least 8. In the example catalogue, the Rolls Royce Ghost earns the highest overall score. Set that performance minimum and the BMW M5 becomes the only recommendation.

## Run it locally

Use Python 3.12 or newer. No packages or API keys are required.

```sh
git clone https://github.com/harouklas/car-finder.git
cd car-finder
python matchmaker.py
```

Enter a whole number from **0 to 10** at each prompt. The program asks again if an entry is invalid. Try these searches in separate runs.

| Performance | Comfort | Practicality | What you'll see |
| ---: | ---: | ---: | --- |
| 0 | 0 | 0 | The Ghost leads. The Audi and Mercedes share second place. |
| 8 | 0 | 0 | Only the BMW meets the performance requirement. |
| 10 | 10 | 10 | No car qualifies. The program suggests lowering the minimums. |

## Why a top-two search returns three cars

Enter `0` at all three prompts to reproduce this shortlist.

```text
Rolls Royce Ghost | Match Score: 8.60/10
Audi A8 | Match Score: 8.20/10
Mercedes Benz S63 | Match Score: 8.20/10
```

The default limit is two. The third result comes from a deliberate choice about how to handle ties.

| Car | Performance | Comfort | Practicality | Match score | Tie-breaker |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rolls Royce Ghost | 5 | 10 | 9 | **8.60** | 9.50 |
| Audi A8 | 7 | 9 | 8 | **8.20** | 8.50 |
| Mercedes Benz S63 | 7 | 8 | 9 | **8.20** | 8.50 |
| BMW M5 | 9 | 7 | 9 | **8.20** | 8.00 |

1. **Filter.** A car qualifies only if it meets every minimum. Matching a minimum exactly counts.
2. **Score.** The default weights are 20 for performance, 40 for comfort and 40 for practicality. For the Audi, the weighted average is `(7 × 20 + 9 × 40 + 8 × 40) / 100 = 8.20`.
3. **Break ties.** Three cars score 8.20. Comfort and practicality carry the most weight, so their average decides the order. The BMW falls behind at 8.00.
4. **Keep a shared place.** The Audi and Mercedes still tie at 8.50. Both make the shortlist, so the order of the catalogue cannot decide which one gets left out.

## Changing the rules

Drivers enter minimums in the terminal. The feature weights and `max_recommendations` are settings at the top of [matchmaker.py](matchmaker.py).

- Try weights of `1, 2, 2`. The scores stay the same because each weighted sum is divided by the total weight.
- Set every weight to zero and the program gives each feature equal importance.
- To add a feature, give it a weight and add a rating under the same key in every car dictionary. The prompts, filters and ranking loop all use those keys.

## Development plan

The four cars use illustrative ratings. Version 0.1 provides a rule-based baseline for future comparisons.

**How often does the top recommendation match the driver's actual choice?** The roadmap builds toward measuring that on real vehicle data.

| Planned milestone | What changes |
| --- | --- |
| **v0.2 · Explain each match** | Separate ranking from terminal input. Show how each rating contributes to the score and which requirement ruled a car out. |
| **v0.3 · Expand the catalogue** | Store vehicle records in SQLite. Track the source, model year and units of each specification. Flag missing values. |
| **v0.4 · Build the web app** | Serve recommendations through FastAPI. Let drivers adjust weights and compare shortlisted cars side by side. |
| **v0.5 · Describe a trip** | Turn a request such as “I drive long distances with two passengers and luggage” into suggested preferences that the driver can review and edit. |
| **v0.6 · Learn from choices** | With consent, collect preferences between pairs of cars. Compare a learned ranking model with the weighted baseline on choices held back from training. |
| **v1.0 · Deploy** | Package the app with Docker and monitor response times, searches with no matches and recommendation quality. |

The hard requirements stay in force throughout. A model that predicts a driver's preferences still has to respect the limits they set.
