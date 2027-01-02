# 1. Introduction: What Statistics Is, and Kinds of Data

Chapter 1 of the statistics course ([chapter map](../README.md)). It is short, but its terms appear in every other chapter and are often asked as 2-mark parts: "define population and sample", "distinguish discrete and continuous variables".

---

## 1. What statistics is ★★

### What happens

A bank branch manager wants to know: "How long do customers wait at the counter?" Writing down one customer's waiting time tells almost nothing. Writing down 40 customers' times, putting them in a table, finding the average and the spread, and then deciding "we need one more teller at lunchtime" is **statistics**.

**Statistics** is the science of **collecting, organising, presenting, analysing and interpreting** numerical data in order to draw conclusions and make decisions.

It has two branches:

| Branch | What it does | Example |
|---|---|---|
| **Descriptive statistics** | Summarises the data you have: tables, graphs, mean, SD | "The average waiting time was 25.5 minutes" |
| **Inferential statistics** | Uses a sample to say something about a larger population, with a measured risk of being wrong | "From 500 customers surveyed, about 70% of all customers want evening banking" |

**Uses:** the government (census, inflation, GDP), banks (credit risk, fraud detection, branch planning), business (sales forecasts), medicine (drug trials), quality control in factories.

**Limitations:**
- Statistics studies **groups**, not individuals: "average income" says nothing about one person.
- Results are true **on average** and only approximately.
- It can be **misused**, for example a biased sample or a misleading graph.
- It deals with **numerical** facts only; qualities must first be turned into counts.

### Key points

- Collect → organise → present → analyse → interpret.
- Descriptive = summarise; inferential = generalise from a sample.

**Exam line:** "Statistics is the science of collecting, organising, presenting, analysing and interpreting numerical data to support decisions."

---

## 2. Population, sample, parameter, statistic ★★★

### What happens

A bank has 2 lakh account holders. It wants their average monthly balance, but checking every account for a survey question is slow, so it picks 500 accounts at random.

| Term | Meaning | In the example |
|---|---|---|
| **Population** | The whole group you want to know about | All 2 lakh account holders |
| **Sample** | The part you actually measure | The 500 selected accounts |
| **Parameter** | A number describing the **population** (usually unknown) | The true average balance, μ |
| **Statistic** | A number computed from the **sample** | The sample's average balance, x̄ |
| **Variable** | A characteristic that changes from unit to unit | Balance, age, account type |
| **Observation** | One recorded value of a variable | Tk 48,500 for one account |

**Census vs sampling:**

| | Census (complete enumeration) | Sampling |
|---|---|---|
| Covers | Every unit of the population | A part |
| Cost and time | High | Low |
| Accuracy | No sampling error, but more room for counting mistakes | Has sampling error, but can be checked more carefully |
| Use when | The population is small, or every unit matters (the national population census) | The population is large, or testing destroys the item (testing bulbs) |

### Key points

- **P**opulation ↔ **p**arameter; **s**ample ↔ **s**tatistic.
- Symbols: population mean μ, SD σ, size N; sample mean x̄, SD s, size n.

**Exam line:** "A parameter describes a population and is usually unknown; a statistic is calculated from a sample and is used to estimate the parameter."

---

## 3. Kinds of variables and data ★★★

### What happens

Look at one customer record: *account type = savings, number of transactions this month = 14, balance = Tk 48,500.75, satisfaction = "good"*. Each field is a different kind of variable, and the kind decides which table, graph and average you may use.

```
Variable
├── Qualitative (categorical): labels, not amounts
│     e.g. account type, branch, gender, satisfaction level
└── Quantitative (numerical): amounts
      ├── Discrete: counted, separate values (0, 1, 2, ...)
      │     e.g. number of transactions, number of ATMs
      └── Continuous: measured, any value in a range
            e.g. balance, waiting time, height, temperature
```

**Quick test:** can it take the value 2.5? A number of transactions cannot, so it is discrete. A waiting time can (2.5 minutes), so it is continuous.

### Scales of measurement

| Scale | What you can do | Example | Allowed average |
|---|---|---|---|
| **Nominal** | Only name or label; no order | Branch name, account type, blood group | Mode |
| **Ordinal** | Order, but the gaps are not equal | Satisfaction: poor < fair < good; class rank | Median, mode |
| **Interval** | Equal gaps, but **no true zero** | Temperature in °C (0 °C is not "no heat") | Mean, median, mode |
| **Ratio** | Equal gaps **and a true zero**; ratios make sense | Income, weight, balance (Tk 0 = nothing) | All; "twice as much" is meaningful |

**Trap:** 20 °C is not "twice as hot" as 10 °C (interval scale), but Tk 20,000 is twice Tk 10,000 (ratio scale).

### Key points

- Qualitative → bar chart or pie chart, mode.
- Discrete → frequency table of values, bar-type chart.
- Continuous → grouped classes, histogram.
- Nominal < ordinal < interval < ratio, in the information each gives.

---

## 4. Collecting data: primary and secondary ★★

### What happens

**Primary data** is collected **first-hand** for your own purpose. **Secondary data** was collected by someone else and you reuse it.

| | Primary | Secondary |
|---|---|---|
| Source | Your own survey or experiment | Published reports, databases, websites |
| Example | A customer satisfaction survey by the bank | Bangladesh Bank annual report, BBS census data |
| Cost and time | High | Low |
| Fit to purpose | Exact | May not fit exactly; check definitions and dates |
| Reliability | Known (you controlled it) | Must be checked |

**Methods of collecting primary data:**
1. **Direct personal interview:** the investigator meets each respondent. Accurate, but costly.
2. **Indirect oral interview:** ask third parties who know the facts, as in an inquiry.
3. **Questionnaire by mail or online:** cheap and wide, but many people do not reply.
4. **Schedules filled by enumerators:** trained staff fill the form while asking, as in a census.
5. **Observation and experiment:** for example counting the queue every 15 minutes.

**A good questionnaire:**
- short, with simple words;
- one idea per question;
- no leading questions ("Don't you agree our service is excellent?");
- questions in a logical order;
- answers easy to tabulate: yes/no, or tick boxes.

### Key points

- Primary = first-hand; secondary = already published.
- Always state the **source** and check the **reliability** of secondary data.

**Exam line:** "Primary data are collected first-hand for a specific purpose; secondary data are obtained from existing published or unpublished sources."

---

## Quick revision

| Question | One-line answer |
|---|---|
| Statistics | Collecting, organising, presenting, analysing and interpreting data |
| Descriptive vs inferential | Summarise the data vs generalise from a sample to a population |
| Parameter vs statistic | Describes the population (μ) vs calculated from a sample (x̄) |
| Discrete vs continuous | Counted (transactions) vs measured (time, balance) |
| Four scales | Nominal, ordinal, interval (no true zero), ratio (true zero) |
| Census vs sample | Every unit vs a part; sampling is cheaper and faster |
| Primary vs secondary | First-hand vs already collected by others |
