"""IMSE 317 final project: 2024 Stack Overflow Developer Survey.

Computes every number shown on the website. Data files (from TidyTuesday,
2024-09-03) go in a folder named data/ next to this script:
  data/stackoverflow_survey_single_response.csv
  data/qname_levels.csv
"""
import csv, math, random, statistics as st

rows = list(csv.DictReader(open('data/stackoverflow_survey_single_response.csv')))
pro = [r for r in rows if r['main_branch'] == '1']  # professional developers
print('responses', len(rows), 'professional', len(pro))

# Lecture 2 (Section 1.3): measures of location for US pay
us = sorted(float(r['converted_comp_yearly']) for r in pro
            if r['country'] == 'United States of America'
            and r['converted_comp_yearly'] not in ('NA', ''))
n = len(us)
k = int(0.10 * n)
print('US n', n, 'mean', round(st.mean(us)), 'median', st.median(us),
      'trimmed mean', round(st.mean(us[k:n - k])))
q1, q3 = 105000, 194000          # quartiles of us
fence = q3 + 1.5 * (q3 - q1)
clean = [x for x in us if 10000 <= x <= fence]
print('without outliers n', len(clean), 'mean', round(st.mean(clean)), 'median', st.median(clean))

# Lecture 5 (Sections 2.4-2.5): conditional probability and independence
rw = [r for r in pro if r['remote_work'] != 'NA']
remote = lambda r: r['remote_work'] == '3'
p_remote = sum(map(remote, rw)) / len(rw)
free = [r for r in rw if r['org_size'] == '10']          # "Just me" (freelancer)
p_remote_free = sum(map(remote, free)) / len(free)
p_free = len(free) / len(rw)
print('P(remote)', round(p_remote, 3), 'P(remote|freelancer)', round(p_remote_free, 3),
      'P(freelancer|remote)', round(p_remote_free * p_free / p_remote, 3))
ai = [r for r in pro if r['ai_select'] != 'NA']
uses = lambda r: r['ai_select'] == '3'
p_ai = sum(map(uses, ai)) / len(ai)
young = [r for r in ai if r['age'] == '1']               # 18-24
print('P(AI)', round(p_ai, 3), 'P(AI|18-24)', round(sum(map(uses, young)) / len(young), 3),
      'P(AI)P(18-24)', round(p_ai * len(young) / len(ai), 3),
      'P(AI and 18-24)', round(sum(map(uses, young)) / len(ai), 3))

# Lecture 8 (Section 3.4): binomial, X = AI users among 10 developers
pmf = [math.comb(10, x) * p_ai**x * (1 - p_ai)**(10 - x) for x in range(11)]
flags = [uses(r) for r in ai]
rng = random.Random(317)
counts = [0] * 11
for _ in range(10000):
    counts[sum(rng.choice(flags) for _ in range(10))] += 1
for x in range(11):
    print(x, round(pmf[x], 4), counts[x] / 10000)
print('E(X)', round(10 * p_ai, 2), 'V(X)', round(10 * p_ai * (1 - p_ai), 2))
