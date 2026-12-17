# What 65,000 developers say about pay, remote work and AI

IMSE 317 Engineering Probability and Statistics final project, Fall 2026, by Rafic Saad.

**Live site:** https://raficsaad321.github.io/developer-survey/

Using the 2024 Stack Overflow Developer Survey (65,437 responses), the site applies three course topics:

- **Measures of location (1.3):** mean vs. median vs. trimmed mean of US developer pay
- **Conditional probability and independence (2.4–2.5):** remote work by company size, AI use by age, Bayes' theorem
- **Binomial distribution (3.4):** how many of 10 developers use AI tools, checked against 10,000 random groups of real answers

## Files

- `index.html`: the website (plain HTML, CSS and JavaScript; charts are hand-drawn SVG)
- `analysis.py`: Python script that computes every number on the site (standard library only)

## Reproducing the numbers

Download `stackoverflow_survey_single_response.csv` and `qname_levels_single_response_crosswalk.csv` (save it as `qname_levels.csv`) from [TidyTuesday 2024-09-03](https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-09-03) into a `data/` folder, then run `python3 analysis.py`.

## Data source

[Stack Overflow 2024 Developer Survey](https://survey.stackoverflow.co/2024/), released under the Open Database License.
