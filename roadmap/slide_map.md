# Slide map: which topic is in which lecture, on which slide

Open-book lookup sheet. Press **Ctrl+F**, type a keyword (e.g. `gini`, `dropout`, `bellman`), then open the named PDF at the slide number given. `W6L12 p.34` = file `W6L12.pdf`, page 34.

Headings come from slide titles, so a term used only in the body text of a slide may not appear. If a search finds nothing, try a broader word or the lecture overview below.

## Lecture overview

| File | Lecture | Slides |
|---|---|---|
| W1L1b | Introduction to Data Science | 56 |
| W1L2 | Data Preparation I | 47 |
| W2L3 | Data Preparation II | 41 |
| W2L4a | Statistics: Describing Data | 36 |
| W2L4b | Probability | 10 |
| W2L4c | Hypothesis Testing | 11 |
| W2L4d | Bayes' Theorem | 8 |
| W2L4e | Naive Bayes | 13 |
| W3L5a | Feature Engineering & Selection | 23 |
| W3L5b | Dimensionality Reduction | 35 |
| W3L6a | Linear Regression I | 20 |
| W4L7 | Polynomial, Ridge & Lasso Regression | 44 |
| W4L8 | Ensemble Learning & Random Forests | 48 |
| W5L10 | Hierarchical Clustering | 45 |
| W6L11 | Support Vector Machines | 39 |
| W6L12 | Gradient Boosting Machines & XGBoost | 60 |
| W7L13 | Neural Networks I | 39 |
| W7L14 | Neural Networks II | 49 |
| W8L15 | Autoregression using ANNs | 47 |
| W8L16 | Deep Learning | 29 |
| W9L17 | Deep Learning Vanishing gradient problem | 28 |
| W9L18 | Convolutional Neural Network | 27 |
| W10L19 | Attention-Based Models | 29 |
| W10L20 | Recurrent Neural Networks (RNNs) | 38 |
| W12L21 | Reinforced Neural Networks | 29 |
| W13L22 | Advanced Reinforcement Learning Architectures | 27 |

## Every heading, by lecture

### Week 1

#### W1L1b - Introduction to Data Science  (56 slides)

- p.1 - Introduction to Data Science
- p.6 - Qualitative or quantitative?
- p.7 - Analysis ≠ Analytics
- p.8 - The ladder — past to future
- p.9 - The whole picture — built live, step by step
- p.10 - Step 0 — the empty map
- p.11 - Step 1 — the first square
- p.12 - Step 2 — two more squares
- p.13 - Step 3 — the past fills in
- p.14 - Step 4 — ML arrives
- p.15 - ML vs AI — where the line sits
- p.16 - Step 5 — the future fills in
- p.17 - Step 6 — the present settles
- p.18 - Step 7 — the full map today
- p.19 - Who does what — the zoo, 2026 deep dive
- p.20 - The skill market, 2026 edition
- p.21 - Industry applications
- p.23 - ML methods — the label fork
- p.24 - What is a label? The clickstream you already know
- p.25 - The unsupervised trio
- p.26 - Autoencoders — the third sibling
- p.27 - The supervised duo
- p.28 - Supervised, unsupervised, or RL? Commit.
- p.29 - Generative AI — and what it changes
- p.30 - GenAI today (2026 reality)
- p.31 - GenAI tomorrow (already visible)
- p.32 - The reality of AI
- p.33 - Expectations vs reality — what stays yours
- p.34 - Discussion — scenarios from the wild
- p.35 - How the discussion works
- p.36 - Scenario 1 — the supermarket that got everything right
- p.37 - Scenario 2 — the recommender that doubled clicks
- p.38 - Scenario 3 — the notification that saved your users
- p.39 - Scenario 4 — the spam filter that ate the contract
- p.40 - Scenario 5 — the recommender that is 90% accurate
- p.41 - Scenario 6 — the credit model that never learns
- p.42 - Scenario 7 — the delivery promise that got faster
- p.43 - Scenario 8 — the hotel that trusted 95%
- p.44 - Scenario 9 — the fitness app that extends lives
- p.45 - Scenario 10 — the surge pricing loop
- p.46 - Scenario 11 — when NOT to use ML (real cases)
- p.48 - Is data science going to be relevant in 5 years?
- p.49 - AI is becoming a skill — data scientists going nowhere
- p.50 - What our course will cover
- p.52 - The 12 weeks
- p.53 - The data you will actually touch
- p.55 - Homework for next week (bring opinions, not code)
- p.56 - Bad advice of the day — the bad data scientist's starter pack

#### W1L2 - Data Preparation I  (47 slides)

- p.1 - Data Preparation I
- p.4 - The job, in numbers
- p.5 - Today's patient: the raw portal dump
- p.6 - The same twelve rows — guilty cells in red
- p.7 - Data understanding
- p.8 - Look first, touch later - be a true data detective
- p.9 - Detective: What kind of data is this?
- p.10 - Structured, semi-structured, unstructured
- p.11 - Know your columns: the measurement ladder
- p.12 - Which columns predict Saturday's attendance?
- p.13 - EDA in three commands
- p.14 - The five data-quality checks
- p.15 - Data cleaning
- p.16 - Missing — first ask WHY, not what
- p.17 - Missing wears costumes — count first
- p.18 - What to do with holes
- p.19 - Duplicates: the quiet bias
- p.20 - Inconsistent categories: 22 spellings, 6 truths
- p.21 - String data — the Starbucks protocol
- p.22 - Numbers hiding as text
- p.23 - Impossible values: domain rules beat statistics
- p.24 - Dates: three formats walked into a column
- p.25 - Outliers: see them first
- p.26, 27 - Noise and outliers
- p.28 - The payoff: same table, different answers
- p.29 - What cleaning actually looks like
- p.30 - Garbage in → garbage out
- p.31 - When dirty data makes history — the defect, in the data (1/2)
- p.32 - When dirty data makes history — the defect, in the data (2/2)
- p.33 - Failure file: the trains that didn't fit
- p.34 - Failure file: Excel vs the human genome
- p.35 - When dirty data makes history
- p.36 - The professional workflow (steal these habits)
- p.37 - Beyond pandas: the cleaning toolbox
- p.38 - One subset, six tools
- p.39 - ydata-profiling — the one-line EDA report
- p.40 - pyjanitor — chainable cleaning verbs
- p.41 - klib — the one-call tidy
- p.42 - missingno — the null pattern as a picture
- p.43 - scrubadub — PII scrubbing
- p.44 - pandera — schemas that fail loud
- p.45 - From slides to practice
- p.46 - Summary — S02
- p.47 - Bad advice of the day — the bad data scientist's playbook

### Week 2

#### W2L3 - Data Preparation II  (41 slides)

- p.1 - Data Preparation II
- p.4 - Where we are on this table
- p.5 - Encoding
- p.6 - Models eat numbers
- p.7 - Label encoding — numbers, but arbitrary
- p.8 - Ordinal encoding — when order is REAL
- p.9 - One-hot encoding — no fake order
- p.10 - Label, ordinal or one-hot: the choice
- p.11 - Pop-quiz: you shout — ordinal or one-hot?
- p.12 - Two professional habits
- p.14 - Why scale: distance has units
- p.15 - The distance lab: four famous apartments
- p.16 - The distance matrix — raw
- p.17 - Normalization — min-max scaling
- p.18 - The apartments, normalized
- p.19 - Raw vs normalized distances — side by side
- p.20 - Standardization — z-score
- p.21 - Both, side by side
- p.22 - Watch it move — the three scalers
- p.23 - When to use which — three pictures
- p.24 - Live: both scalers on our columns
- p.25 - Normalize or standardize?
- p.26 - Outliers II: detect them first
- p.27 - Outliers II: the capping challenge
- p.29 - The golden rule of machine learning
- p.30 - The split: train / test
- p.31 - The split, on real rows
- p.32 - Three sets, three jobs
- p.33 - Pop-quiz: how would you cut 80–20?
- p.34 - Stratification: keep the mix honest
- p.35 - k-fold cross-validation
- p.36 - k-fold, the full picture
- p.37 - Leakage: the mistake that invalidates everything
- p.38 - Leakage, in numbers
- p.39 - When transformations go wrong — famous cases
- p.40 - The model-ready checklist
- p.41 - Bad advice of the day — the bad data scientist's playbook

#### W2L4a - Statistics: Describing Data  (36 slides)

- p.1 - Statistics: Describing Data
- p.5 - The planes that came back
- p.6 - Two branches, two jobs
- p.7 - Descriptive or inferential?
- p.8 - What you will explain today
- p.10 - The mean — balance point
- p.11 - The mean lies, quietly
- p.12 - Price vs area — two features, one story
- p.13 - Two averages for growth & speed
- p.14 - Median & mode, on real columns
- p.16 - Mean deviation — the slide we corrected
- p.17 - Variance and σ
- p.18 - Quartile deviation & standard error
- p.19 - Spread of the actual market
- p.20 - Which measure, which job?
- p.22 - Do columns move together? r −1 1
- p.25 - Bernoulli: one listing — does it have parking?
- p.26 - Four flips: the Binomial
- p.27 - Poisson: how many views does a listing get?
- p.28 - Exponential: how long until it sells?
- p.29 - Normal — and the 68–95–99.7 rule
- p.30 - Prices are lognormal — that's WHY the mean lies
- p.32 - Poisson vs Normal
- p.34 - Task (from the original deck)
- p.35 - What you can brief the board on now

#### W2L4b - Probability  (10 slides)

- p.1 - Probability
- p.3 - A deck of cards: marginal probability
- p.4 - Card example: the intersection
- p.5 - Conditional probability
- p.6 - The employee table
- p.7 - The probability tree
- p.8 - Conditionals on the table
- p.9 - Conditional ≠ joint — the hiring scenario
- p.10 - Are these two events independent?

#### W2L4c - Hypothesis Testing  (11 slides)

- p.1 - Hypothesis Testing
- p.2 - Confidence intervals
- p.5 - The two-mean t-test
- p.6 - Worked example: is height ↔︎ weight real?
- p.7 - The p-value — and the benchmark α
- p.8 - A/B test: does the loyalty plan lift baskets?
- p.11 - Back to the board — step 2: run it and decide

#### W2L4d - Bayes' Theorem  (8 slides)

- p.1 - Bayes' Theorem
- p.3 - The theorem — and the name of every part
- p.4 - Monty Hall: choose a door
- p.5 - Monty Hall: the 10-door gut check
- p.6 - Monty Hall, by Bayes
- p.7 - Bayes at work: scoring a sales lead
- p.8 - Bayes in production: who is a flagged customer?

#### W2L4e - Naive Bayes  (13 slides)

- p.1 - Naive Bayes
- p.2 - The problem: look up the match
- p.3 - The flip that becomes a classifier
- p.6 - The counts, in bricks
- p.8 - Score the inbox — by hand
- p.10 - Naive Bayes, live — 5572 real SMS

### Week 3

#### W3L5a - Feature Engineering & Selection  (23 slides)

- p.1 - Feature Engineering & Selection
- p.5 - The problem — and our hypotheses
- p.6 - Build them (on the real churn table)
- p.7 - The deliverable of engineering: show the plot
- p.8 - Interactions: the jackpot
- p.11 - Transform: tame the skew
- p.14 - Filter: mutual information
- p.15 - Filter, the classic: correlation
- p.17 - Embedded: the model selects itself
- p.18 - The honest A/B: does any of it matter?
- p.20 - Pitfall: dimensionality vanity

#### W3L5b - Dimensionality Reduction  (35 slides)

- p.1 - Dimensionality Reduction
- p.3 - What is a dimension?
- p.5 - Prepare the features: normalise, then bin
- p.7 - 1 dimension: 10 boxes, 51 points
- p.8 - 2 dimensions: 100 boxes
- p.9 - 3 dimensions: 1000 boxes
- p.11 - Three cures
- p.14 - Step 0 — plot the data
- p.15 - Step 1 — data analysis
- p.16 - Step 2 — find the centre
- p.17 - Step 3 — recenter
- p.18 - Step 4 — find the best-fit line
- p.19 - Step 4a — the classic definition
- p.20 - Step 4b — the PCA definition
- p.21 - Step 5 — eigenvector & eigenvalue
- p.22 - Eigenvectors, seen
- p.23 - Why eigenvectors matter
- p.24 - Eigenvectors at work: PageRank in ten lines
- p.25 - Step 6 — principal component 2
- p.26 - Step 7 — rotate the axes
- p.27 - Step 8 — PC3, PC4, … PCn
- p.28 - Step 9 — the scree plot: how many to keep?
- p.29 - PCA in code — the scree, honestly
- p.31 - Pop-quiz — PCA: before or after the split?
- p.32 - What is PC1 made of? Loadings
- p.34 - Conclusion

#### W3L6a - Linear Regression I  (20 slides)

- p.1 - Linear Regression I
- p.4 - Patterns and noise
- p.5 - The tip problem: the mean is a model
- p.6 - Squared errors: no escape route
- p.7 - One feature: tips vs bills
- p.8 - The best line, by arithmetic
- p.9 - OLS as loss minimisation
- p.10 - Scoring a regression
- p.11 - Bias & variance: two failure modes
- p.15 - Same data, three polynomials
- p.16 - The trade-off, measured
- p.17 - Lab close: house prices

### Week 4

#### W4L7 - Polynomial, Ridge & Lasso Regression  (44 slides)

- p.1 - Polynomial, Ridge & Lasso Regression
- p.5 - Where OLS stands
- p.6 - Quiz: the memo's 36-column model
- p.7 - Quiz: the memo's one-column model
- p.9 - The idea: bend the line without leaving OLS
- p.10 - The price of flexibility, priced
- p.11 - Bias or variance? The signature is in the data
- p.12 - Quiz: which degree do we ship?
- p.14 - One split, one opinion
- p.15 - K-fold: every row takes a turn
- p.16 - CV, live: ranking the polynomials
- p.18 - Real datasets arrive over-dressed
- p.19 - Two features, fitted separately and together
- p.20 - When OLS breaks in real life
- p.21 - The memo's model, computed
- p.22 - Quiz: which feature matters most?
- p.23 - The intuition: a weight is a claim
- p.24 - What's most likely? The row count decides
- p.25 - Two candidate fits, by hand
- p.27 - Ridge: tax the squared weights
- p.28 - Ridge by hand: the slope pays tax
- p.29 - Sweeping λ: the line surrenders gracefully
- p.30 - What ridge is for: ask it a real question
- p.31 - Ridge, live: error falls, weights shrink
- p.32 - Why not plain OLS? Watch the weights swing
- p.35 - Lasso, live: counting the survivors
- p.36 - Lasso by hand: the slope pays half
- p.37 - Ridge or lasso? The Dubai taxi test
- p.38 - L1 or L2? Experiment one — our seven columns
- p.39 - Experiment two — tenure & orders, the correlated pair
- p.40 - The practice checklist
- p.41 - The memo, answered — live
- p.42 - Lab close: the degree-10 blowup

#### W4L8 - Ensemble Learning & Random Forests  (48 slides)

- p.1 - Ensemble Learning & Random Forests
- p.5 - The data: predict a player's rating
- p.6 - A tree fitted to data
- p.7 - How a tree measures a question: Gini and entropy
- p.8 - The best split: try every cut on both features
- p.9 - The winner, drawn
- p.10 - Quiz: a house 100 km from the station
- p.11 - Our tree, grown on six rows — four levels deep
- p.12 - Quiz: trace these customers through our own tree
- p.13 - Trees on real data: memorization, measured
- p.14 - Same data, different sample — different tree
- p.15 - Part II — Ensembles
- p.16 - The fix: ask many, average
- p.17 - Bootstrapping: dice, rows, repeats
- p.18 - Bagging: bootstrap + aggregating
- p.19 - Quiz: the mystery of the missing rows
- p.20 - Part III — Random Forests
- p.21 - Bagging vs random forest — the one difference
- p.22 - Growing one forest tree
- p.23 - Every split gets a feature lottery
- p.24 - Step 2 — the tree grows on
- p.25 - Build a lot of trees — that's the forest
- p.26 - OOB: the free validation set
- p.27 - Forest vs tree, measured — OOB included
- p.28 - Tuning the forest, live
- p.29 - Random forests: the trade-offs
- p.30 - Feature importance — the explainability answer
- p.31 - Why is Distance the important one? (the real-estate table)
- p.32 - Quiz: where does importance stop being real?
- p.33 - The verdict: the noise floor, live
- p.34 - Part IV — Boosting
- p.35 - Boosting: learn from mistakes, one step at a time
- p.36 - The demo data: one real column, in code
- p.37 - Step 1 — start at the mean
- p.38 - Step 2 — a small tree fits the leftovers
- p.39 - Step 3 — add it on
- p.40 - Steps 4…300 — repeat, with small steps
- p.41 - The engine underneath: gradient descent
- p.42 - Global vs local minima — where you start matters
- p.43 - AdaBoost: the hard rows get a bigger voice
- p.44 - Boosting on our data — and when to stop
- p.45 - Quiz: more trees, always better?
- p.46 - Lab close: boosting the grade — and the spend

### Week 5

#### W5L10 - Hierarchical Clustering  (45 slides)

- p.1 - Hierarchical Clustering
- p.5 - Reminder — centroid-based: k-means, step 0a
- p.7 - k-means, step 1 — relocate the centroids
- p.8 - k-means, step N — nothing moves: converged
- p.9 - Reminder — density-based: DBSCAN, the setup
- p.10 - DBSCAN's three roles: core, border, outlier
- p.12 - What DBSCAN sees: the density map
- p.13 - Reminder — model-based: GMM, step 0a
- p.14 - GMM, step 0b — assign by likelihood
- p.16 - GMM, step 1b — look up every point's membership
- p.17 - GMM, step 1c — reassign: the colors shift
- p.18 - GMM, step N — converged distributions
- p.19 - Why hierarchical, then?
- p.20 - The whole story in one picture
- p.22 - Step 0 — every point is its own cluster
- p.23 - Step 1 — merge the closest pair
- p.24 - Step 2 — the rows merge: scan again
- p.25 - Step 3 — tight pairs lock in early
- p.26 - Step 4 — clusters absorb clusters
- p.27 - Step 5 — the super-clusters reach
- p.28 - Step 6 — one cluster; the journey was the answer
- p.29 - The tree, read
- p.31 - Meet the 24
- p.32 - Scale first — watch the distances change
- p.33 - The proximity matrix, real size
- p.34 - Quiz: who merges first?
- p.35 - Live: 23 merges, one tree
- p.36 - The board's tree — 24 customers, ward linkage
- p.37 - Quiz: how many segments does the board get?
- p.39 - “Close” needs a number: three distances
- p.40 - Linkage: distance between clusters
- p.41 - Quiz: which linkage chains?
- p.43 - And the segments are…

### Week 6

#### W6L11 - Support Vector Machines  (39 slides)

- p.1 - Support Vector Machines
- p.5 - (a) Creating the target column
- p.6 - (b) Four customers move to test — pick your fence
- p.9 - Soft margins: pay for mistakes instead
- p.11 - Two dimensions: quiz
- p.12 - Support vectors: the fence touches only a few
- p.13 - The geometry, in plain words
- p.14 - Droplet: the fence, live — a real one
- p.15 - The price of a mistake, live
- p.16 - No straight fence works here
- p.17 - Lift the data: fouls → fouls²
- p.18 - The kernel trick — lift without lifting
- p.19 - The kernel menu
- p.20 - Same data, four fences
- p.21 - The four kernels on real customers
- p.22 - Droplet: scale first — the money shouts
- p.23 - Droplet: the early-warning bake-off
- p.24 - The bake-off, drawn — who misses which customer
- p.25 - Droplet: the gamma dial
- p.27 - The board's fence, live
- p.28 - Quiz: what does the support-vector share tell you?
- p.29 - Many classes: the question
- p.30 - One vs all — k fences, highest score wins
- p.31 - Green wins
- p.32 - The tally
- p.33 - Quiz: count the classifiers
- p.34 - The tiers, live
- p.35 - How one-vs-one looks in code — and on a map
- p.36 - SVR — the same machinery, for numbers
- p.37 - When SVM, when not

#### W6L12 - Gradient Boosting Machines & XGBoost  (60 slides)

- p.1 - Gradient Boosting Machines & XGBoost
- p.4 - Today — four stops
- p.6 - One tree: nested questions, total confidence
- p.7 - The forest fix: ask many, average
- p.8 - Boosting's answer: sequence, not parallel
- p.9 - Why “gradient”? Follow the slope
- p.10 - Part 0 in one breath
- p.12 - The scouting table: 20 players
- p.13 - Four candidate stumps, scored
- p.14 - Stump 1: Age ≤ 22.5
- p.15 - The amount of say
- p.16 - Our stump on the curve
- p.17 - Quiz — the amount of say
- p.18 - Why e to the alpha?
- p.19 - Scale, then normalize
- p.20 - Normalize — the next stump's table
- p.21 - Stump 2: the reweighted search
- p.22 - Keep boosting
- p.23 - The final vote
- p.24 - Part 1 in one breath
- p.26 - New target, same 20 players: the rating
- p.27 - The leftovers
- p.28 - prediction: 65.75
- p.29 - Learning rate: take the small step
- p.30 - The loop
- p.31 - Trace one row through the loop
- p.32 - Round by round, the leftovers shrink
- p.33 - Watch the error distribution shrink
- p.34 - The fit snaps to the data
- p.35 - Residuals are the gradient
- p.36 - By hand: ten houses (the lab, live)
- p.37 - Quiz — one shrunk step
- p.38 - Part 2 in one breath
- p.40 - What XGBoost adds
- p.41 - Similarity: how much do the leftovers agree?
- p.42 - Gain — and the price of a split
- p.43 - Leaf values: doubt, built in
- p.44 - Quiz — the dial
- p.45 - Second-order steps (the short version)
- p.46 - The churn showdown
- p.47 - The small differences that matter
- p.48 - The dials, honestly
- p.49 - Overfitting, watched live
- p.50 - Honest numbers: leakage beats boosting
- p.51 - Part 3 in one breath
- p.53 - Three families, one table
- p.54 - The architecture
- p.55 - The leakage trap
- p.56 - The warehouse leaderboard
- p.57 - Quiz — stacking the boosters
- p.58 - Part 4 in one breath

### Week 7

#### W7L13 - Neural Networks I  (39 slides)

- p.1 - Neural Networks I
- p.4 - The method shelf so far
- p.6 - From biology to arithmetic
- p.7 - The perceptron
- p.8 - Step 1 — the data arrives
- p.9 - Step 2 — weights scale each input
- p.10 - Step 3 — the weighted sum
- p.11 - Step 4 — the activation decides
- p.12 - The whole table, no training
- p.13 - Quiz: an unseen point (−1, −1)
- p.14 - A perceptron is a straight line
- p.15 - Training one neuron: Hebb's rule
- p.16 - Row 3 fires wrongly — the weights move
- p.17 - The learned model, tested
- p.18 - Quiz: the learned model meets a new row t = 1 (2, −5) y^ x1 x2 = step( −0.1 )
- p.20 - Quiz: the line's last case
- p.21 - The fix, applied: nine weights settle XOR
- p.22 - Activation functions: the shortlist
- p.23 - The wider zoo (don't memorize it)
- p.24 - Same inputs, bent outputs
- p.25 - Stack them: the network
- p.27 - The signal and the window
- p.28 - Attempt 1 — build the fit by hand
- p.29 - Assembling the tent
- p.30 - Attempt 2 — the real dip meets the net
- p.31 - The forward pass, by hand (day 10)
- p.32 - Epoch 1 across the window
- p.33 - What each neuron contributes
- p.34 - Let it train
- p.35 - Swap the switch, keep the skeleton
- p.36 - Under the hood: the learning loop
- p.37 - The lab menu (after the break)

#### W7L14 - Neural Networks II  (49 slides)

- p.1 - Neural Networks II
- p.6 - Reminder: the perceptron
- p.7 - Reminder: activation functions
- p.10 - Data: case 1 — a relay of two scatters
- p.11 - Linear + linear: substitute
- p.12 - Relay one change through the chain
- p.13 - The chain rule
- p.14 - Quiz: run the relay yourself 3 x z = −1 = + +3 y z −1 × 3 = −3 × (−3) = −2
- p.16 - The chain rule, non-linear leg — worked
- p.17 - The slope now depends on where you stand
- p.18 - Quiz: read the tangent x2 z = 0.125 −0.125x + 0.25 x x = 6 0.25x −0.125 = 0 ⇒x = 0.5
- p.21 - Strategy 1 — measure everything (hot & cold)
- p.26 - Strategy 1 verdict — expensive, and still approximate
- p.27 - The measured map, read with slopes
- p.28 - Strategy 2 — ask the derivative where slope = 0
- p.29 - Worked: differentiate the SSR SSR = (a·x1 − 0.33)² + (a·x2 − 2.66)² + (a·x3 − 3.5)² + (a·x4 − 4.5)²
- p.30 - Gradient Descent: step 1
- p.31 - Quiz: compute step 2 yourself = 28a −46.32 α = 0.01 a1 = −0.2568 a2
- p.32 - Steps 2, 3, … N — the ball rolls to the bottom
- p.33 - Gradient Descent: Learning rate — all four
- p.34 - One chart, four learning rates
- p.35 - Too many equations — go stochastic
- p.36 - SGD: single point per step
- p.37 - SGD: mini-batch per step
- p.38 - Two knobs? Meet the gradient
- p.39 - The gradient descent algorithm
- p.40 - Backpropagation
- p.41 - The case net, and the knob we start with
- p.42 - The fit is bent wrong, not just shifted
- p.44 - The loss for one bias
- p.45 - The chain, term by term
- p.46 - Every parameter gets its own chain

### Week 8

#### W8L15 - Autoregression using ANNs  (47 slides)

- p.1 - Autoregression using ANNs
- p.3 - read detect build judge
- p.5 - What is a time series?
- p.6 - The four components of every series
- p.7 - Quiz — components in the wild
- p.8 - Visualization in finance
- p.9 - Quiz — look before you model
- p.11 - Trend: the long swing
- p.12 - The moving average
- p.13 - Reading the MA: a trend detector
- p.14 - Quiz — trust the rule, not the eye
- p.16 - Seasonality: the repeating swing
- p.17 - Seasonal decomposition
- p.18 - The decomposition detector
- p.20 - The ACF: correlation with your own past
- p.21 - ACF on the two sales files
- p.23 - ACF → the model's window
- p.25 - Autoregression: regression on your own past
- p.26 - Stationarity: the rule must hold every day
- p.27 - Quiz — which one can we model?
- p.28 - The lag matrix
- p.29 - Quiz — the shuffle
- p.30 - Split in time — never shuffle
- p.31 - Baselines first
- p.33 - From AR(p) to the AR-NN
- p.34 - The MLP autoregressor
- p.35 - Choosing p (and k): measure, don't guess
- p.36 - Walk-forward validation
- p.37 - Honest results: financial returns
- p.38 - The honest scoreboard: Bazario revenue
- p.39 - Quiz — what do you ship?
- p.40 - Looking further ahead: recursive forecasting
- p.41 - Beyond the lags: exogenous inputs (NARX)
- p.43 - NeuralProphet: the decomposable deep forecaster
- p.44 - When ANNs, when classical
- p.45 - Pitfalls (each one has ended a real project)

#### W8L16 - Deep Learning  (29 slides)

- p.1 - Deep Learning
- p.3 - Why Deep Learning?
- p.4 - The Evolution to "Deep"
- p.5 - Deep Learning Models
- p.6 - Unsupervised Deep Learning Models
- p.7 - Multi-Layer Perceptrons (MLPs)
- p.8 - What is Unsupervised Learning?
- p.9 - Exercise on Clustering
- p.10 - Why Unsupervised Deep Learning?
- p.11 - Autoencoders (AEs)
- p.13 - Core Architecture: Encoder & Decoder
- p.14 - Exercise Autoencoder
- p.15 - Dimensionality Reduction
- p.16 - Denoising Autoencoders
- p.17 - Self-Organizing Maps (SOMs)
- p.18 - Competitive Learning & Topology Preservation
- p.19 - SOM Architecture: The Neuron Grid
- p.21 - Competition & Best Matching Unit (BMU)
- p.22 - Numerical Examples
- p.23 - Exercise on BMU
- p.24 - Cooperation & Adaptation
- p.26 - Weight Update Step
- p.27 - Exercise Weight updating
- p.28 - Applications

### Week 9

#### W9L17 - Deep Learning Vanishing gradient problem  (28 slides)

- p.1 - Deep Learning Vanishing gradient problem
- p.2 - Neural Network Types
- p.3 - The Evolution to "Deep"
- p.4 - Deep Neural Networks breakthrough
- p.5 - Vanishing gradient problem
- p.6 - GRADIENT DESCENT METHOD
- p.7 - Exercise Gradient Descent
- p.8 - Computing the gradient via the chain rule for the
- p.10 - Layers do not learn at the same speed Unstable gradients
- p.11 - Exercise Vanishing Gradients
- p.12, 14, 15 - Solution – Layer-wise Unsupervised Pre-training
- p.13 - Autoencoder
- p.16 - Exercise Autoencoder Stacked
- p.17 - Activation Function
- p.19 - Exercise Sigmoid and Relu Derivatives
- p.20 - Training Networks
- p.21 - Weight Initialization
- p.22 - low mid high-level features in deep learning
- p.23 - Exercise Low Mid High Features
- p.24 - Overfitting & Underfitting
- p.25 - Regularization
- p.26 - Dropout Regularization
- p.27 - Batch Normalization

#### W9L18 - Convolutional Neural Network  (27 slides)

- p.1 - Convolutional Neural Network
- p.3 - Introduction
- p.4 - The Visual Cortex
- p.5 - The Convolution Layer
- p.7 - Exercise Convolution using Excel
- p.8 - Convolutional Features
- p.9 - Filters as Learnable Feature Detectors
- p.10 - Exercise Feature Map
- p.11 - Feature Detector
- p.12 - Hyperparameters: Stride and Padding
- p.13 - Stride in CNN
- p.14 - Exercise Padding and Stride in Excel
- p.15 - The Activation Layer
- p.16 - Pooling Layers
- p.18 - Fully Connected (FC) Layer
- p.19 - Assembling a Classic CNN Architecture
- p.20 - Convolutional Deep Nets
- p.21 - The Training Process
- p.22 - Landmark Architectures
- p.23 - AlexNet (2012)
- p.24 - VGGNet (2014)
- p.25 - Exercise VGG16 Architecture
- p.26 - Exercise Prediction using VGG16

### Week 10

#### W10L19 - Attention-Based Models  (29 slides)

- p.1 - Attention-Based Models
- p.3 - self-attention mechanism analogy
- p.4 - Kahoot Qiuz
- p.5 - The Core Innovation: Self-Attention
- p.6 - Example
- p.7 - Exercise Attention Example
- p.8 - Self-Attention: Query, Key, and Value Concepts
- p.9 - Exercise Embeddings for Tokens
- p.11 - Attention Score Computation: The Process
- p.12 - Softmax: Apply a softmax function to the scaled scores. This converts the scores into probabilities
- p.13 - Scaled Dot-Product Attention
- p.14 - Exercise Query and Value Computation
- p.15 - Transformers are Order-Agnostic
- p.16 - Positional Encoding
- p.17 - Exercise Positional Encoding
- p.18 - Multi-Head Attention: Capturing Diverse Relationships
- p.19 - Major Attention-Based Models & Architectures
- p.20 - The "Attention Is All You Need" paper introduced a full Encoder-Decoder
- p.21 - The Transformer Family: A Taxonomy
- p.22 - Encoder-only Models
- p.23 - Use Cases for Encoder-only Models
- p.24 - Decoder-only Models
- p.25 - Use Cases for Decoder-only Models
- p.26 - Encoder-Decoder Models
- p.27 - “The Transformers" or "Sequence-to-Sequence (Seq2Seq) Models.“
- p.28 - Fine-tuning for Downstream Tasks

#### W10L20 - Recurrent Neural Networks (RNNs)  (38 slides)

- p.1, 7, 9, 11, 15 - Recurrent Neural Networks (RNNs)
- p.4 - Artificial Neural Networks Review
- p.6 - Feed Forward ANN Review
- p.8 - What is RNN?
- p.10 - Exercise Stock Market Data and Mapping
- p.12 - Hidden State Computation
- p.13 - Memory in RNN
- p.14 - Problem Based Learning
- p.16 - Exercise RNN Stock Forecasting
- p.17 - RNN – mapping sequences
- p.18, 20, 22 - Quiz on RNN Application
- p.24 - Training an RNN
- p.26 - Exercise Loss and Total Loss Computation
- p.27 - Short Memory Problem
- p.28 - Long-Distance Dependencies
- p.29 - LSTM Long Short-Term Memory
- p.30 - LSTM Structure
- p.31, 33, 34, 35 - LSTM Gates
- p.32 - LSTM Cell

### Week 12

#### W12L21 - Reinforced Neural Networks  (29 slides)

- p.1 - Reinforced Neural Networks
- p.3 - Foundations of Reinforcement Learning
- p.4 - Core Components
- p.5 - Exercise Game of Maze AI Agent
- p.6 - REWARDs
- p.7 - Q Table
- p.8 - Exercise Maze Q Table GAME
- p.9 - The Goal: Maximize Cumulative Reward
- p.10 - Reinforcement Learning Demo
- p.11 - Initial Setup
- p.12 - A Single Move
- p.13 - The Calculation
- p.14 - Updated Q-Table
- p.15 - Exercise to compute Q Table
- p.16 - Formalizing the Problem: MDPs
- p.17 - Value Functions
- p.18 - Action-Value Function (Qπ(s,a)): The expected return starting from state s, taking action a, and then following policy
- p.19 - The Bellman Expectation Equation
- p.20 - Exercise of Maze compute value of state
- p.21 - Value-Based Learning
- p.22 - The Q-Learning Update Rule
- p.23 - The Bellman Optimality Equation
- p.24 - Exercise Robot Learning
- p.25 - The Problem with Q-Tables
- p.26 - Neural Networks in RL
- p.27 - Deep Q-Networks (DQN)
- p.28 - Policy-Based Learning

### Week 13

#### W13L22 - Advanced Reinforcement Learning Architectures  (27 slides)

- p.1 - Advanced Reinforcement Learning Architectures
- p.3 - Q Table
- p.4 - limitation of Q-table
- p.5 - Lack of Generalization
- p.6 - Data Inefficiency
- p.7 - Foundations of Deep RL
- p.8 - Research Example
- p.9 - From Tabular to Approximate RL
- p.10 - Exercise The Runner
- p.11 - Deep Q-Networks (DQN): The Breakthrough
- p.12 - Exercise High Correlation
- p.13 - High Correlation
- p.14 - CNN Model Unstable Training
- p.15 - DQN Core Concepts: Stability
- p.16 - The DQN Improvements
- p.17 - Exercise Stable CNN Training
- p.18 - Policy Gradient
- p.19 - Policy Gradient Theorem & REINFORCE
- p.20 - AI Agents
- p.22 - DeepMind's AlphaGo
- p.23 - AlphaGo
- p.24 - OpenAI Five (Dota 2) & AlphaStar (StarCraft II)
- p.25 - Robotic Arm Manipulation
- p.26 - Data Center Cooling (Google)
