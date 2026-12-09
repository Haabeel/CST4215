# Course topics extracted from lecture slides

Each section is one lecture deck (W = week, L = lecture, letter = part). Bullets are the slide headings in order, so they show how each lecture builds. Use them to produce a study roadmap for a hackathon + a 20-minute MCQ/descriptive quiz.

## Week 1

### W1L1b - Introduction to Data Science  (56 slides)
- Qualitative or quantitative?
- Analysis ≠ Analytics
- The ladder — past to future
- The whole picture — built live, step by step
- Step 0 — the empty map
- Step 1 — the first square
- Step 2 — two more squares
- Step 3 — the past fills in
- Step 4 — ML arrives
- ML vs AI — where the line sits
- Step 5 — the future fills in
- Step 6 — the present settles
- Step 7 — the full map today
- Who does what — the zoo, 2026 deep dive
- The skill market, 2026 edition
- Industry applications
- ML methods — the label fork
- What is a label? The clickstream you already know
- The unsupervised trio
- Autoencoders — the third sibling
- The supervised duo
- Supervised, unsupervised, or RL? Commit.
- Generative AI — and what it changes
- GenAI today (2026 reality)
- GenAI tomorrow (already visible)
- The reality of AI
- Expectations vs reality — what stays yours
- Discussion — scenarios from the wild
- How the discussion works
- Scenario 1 — the supermarket that got everything right
- Scenario 2 — the recommender that doubled clicks
- Scenario 3 — the notification that saved your users
- Scenario 4 — the spam filter that ate the contract
- Scenario 5 — the recommender that is 90% accurate
- Scenario 6 — the credit model that never learns
- Scenario 7 — the delivery promise that got faster
- Scenario 8 — the hotel that trusted 95%
- Scenario 9 — the fitness app that extends lives
- Scenario 10 — the surge pricing loop
- Scenario 11 — when NOT to use ML (real cases)
- Is data science going to be relevant in 5 years?
- AI is becoming a skill — data scientists going nowhere
- What our course will cover
- The 12 weeks
- The data you will actually touch
- Homework for next week (bring opinions, not code)
- Bad advice of the day — the bad data scientist's starter pack

### W1L2 - Data Preparation I  (47 slides)
- The job, in numbers
- Today's patient: the raw portal dump
- The same twelve rows — guilty cells in red
- Data understanding
- Look first, touch later - be a true data detective
- Detective: What kind of data is this?
- Structured, semi-structured, unstructured
- Know your columns: the measurement ladder
- Which columns predict Saturday's attendance?
- EDA in three commands
- The five data-quality checks
- Data cleaning
- Missing — first ask WHY, not what
- Missing wears costumes — count first
- What to do with holes
- Duplicates: the quiet bias
- Inconsistent categories: 22 spellings, 6 truths
- String data — the Starbucks protocol
- Numbers hiding as text
- Impossible values: domain rules beat statistics
- Dates: three formats walked into a column
- Outliers: see them first
- Noise and outliers
- The payoff: same table, different answers
- What cleaning actually looks like
- Garbage in → garbage out
- When dirty data makes history — the defect, in the data (1/2)
- When dirty data makes history — the defect, in the data (2/2)
- Failure file: the trains that didn't fit
- Failure file: Excel vs the human genome
- When dirty data makes history
- The professional workflow (steal these habits)
- Beyond pandas: the cleaning toolbox
- One subset, six tools
- ydata-profiling — the one-line EDA report
- pyjanitor — chainable cleaning verbs
- klib — the one-call tidy
- missingno — the null pattern as a picture
- scrubadub — PII scrubbing
- pandera — schemas that fail loud
- From slides to practice
- Summary — S02
- Bad advice of the day — the bad data scientist's playbook

## Week 2

### W2L3 - Data Preparation II  (41 slides)
- Where we are on this table
- Encoding
- Models eat numbers
- Label encoding — numbers, but arbitrary
- Ordinal encoding — when order is REAL
- One-hot encoding — no fake order
- Label, ordinal or one-hot: the choice
- Two professional habits
- Why scale: distance has units
- The distance lab: four famous apartments
- The distance matrix — raw
- Normalization — min-max scaling
- The apartments, normalized
- Raw vs normalized distances — side by side
- Standardization — z-score
- Both, side by side
- Watch it move — the three scalers
- When to use which — three pictures
- Live: both scalers on our columns
- Normalize or standardize?
- Outliers II: detect them first
- Outliers II: the capping challenge
- The golden rule of machine learning
- The split: train / test
- The split, on real rows
- Three sets, three jobs
- Stratification: keep the mix honest
- k-fold cross-validation
- k-fold, the full picture
- Leakage: the mistake that invalidates everything
- Leakage, in numbers
- When transformations go wrong — famous cases
- The model-ready checklist
- Bad advice of the day — the bad data scientist's playbook

### W2L4a - Statistics: Describing Data  (36 slides)
- The planes that came back
- Two branches, two jobs
- Descriptive or inferential?
- What you will explain today
- The mean — balance point
- The mean lies, quietly
- Price vs area — two features, one story
- Two averages for growth & speed
- Median & mode, on real columns
- Mean deviation — the slide we corrected
- Variance and σ
- Quartile deviation & standard error
- Spread of the actual market
- Which measure, which job?
- Do columns move together? r −1 1
- Bernoulli: one listing — does it have parking?
- Four flips: the Binomial
- Poisson: how many views does a listing get?
- Exponential: how long until it sells?
- Normal — and the 68–95–99.7 rule
- Prices are lognormal — that's WHY the mean lies
- Poisson vs Normal
- Task (from the original deck)
- What you can brief the board on now

### W2L4b - Probability  (10 slides)
- A deck of cards: marginal probability
- Card example: the intersection
- Conditional probability
- The employee table
- The probability tree
- Conditionals on the table
- Conditional ≠ joint — the hiring scenario
- Are these two events independent?

### W2L4c - Hypothesis Testing  (11 slides)
- Confidence intervals
- The two-mean t-test
- Worked example: is height ↔︎ weight real?
- The p-value — and the benchmark α
- A/B test: does the loyalty plan lift baskets?
- Back to the board — step 2: run it and decide

### W2L4d - Bayes' Theorem  (8 slides)
- The theorem — and the name of every part
- Monty Hall: choose a door
- Monty Hall: the 10-door gut check
- Monty Hall, by Bayes
- Bayes at work: scoring a sales lead
- Bayes in production: who is a flagged customer?

### W2L4e - Naive Bayes  (13 slides)
- The problem: look up the match
- The flip that becomes a classifier
- The counts, in bricks
- Score the inbox — by hand
- Naive Bayes, live — 5572 real SMS

## Week 3

### W3L5a - Feature Engineering & Selection  (23 slides)
- The problem — and our hypotheses
- Build them (on the real churn table)
- The deliverable of engineering: show the plot
- Interactions: the jackpot
- Transform: tame the skew
- Filter: mutual information
- Filter, the classic: correlation
- Embedded: the model selects itself
- The honest A/B: does any of it matter?
- Pitfall: dimensionality vanity

### W3L5b - Dimensionality Reduction  (35 slides)
- What is a dimension?
- Prepare the features: normalise, then bin
- 1 dimension: 10 boxes, 51 points
- 2 dimensions: 100 boxes
- 3 dimensions: 1000 boxes
- Three cures
- Step 0 — plot the data
- Step 1 — data analysis
- Step 2 — find the centre
- Step 3 — recenter
- Step 4 — find the best-fit line
- Step 4a — the classic definition
- Step 4b — the PCA definition
- Step 5 — eigenvector & eigenvalue
- Eigenvectors, seen
- Why eigenvectors matter
- Eigenvectors at work: PageRank in ten lines
- Step 6 — principal component 2
- Step 7 — rotate the axes
- Step 8 — PC3, PC4, … PCn
- Step 9 — the scree plot: how many to keep?
- PCA in code — the scree, honestly
- What is PC1 made of? Loadings
- Conclusion

### W3L6a - Linear Regression I  (20 slides)
- Patterns and noise
- The tip problem: the mean is a model
- Squared errors: no escape route
- One feature: tips vs bills
- The best line, by arithmetic
- OLS as loss minimisation
- Scoring a regression
- Bias & variance: two failure modes
- Same data, three polynomials
- The trade-off, measured
- Lab close: house prices

## Week 4

### W4L7 - Polynomial, Ridge & Lasso Regression  (44 slides)
- Where OLS stands
- The idea: bend the line without leaving OLS
- The price of flexibility, priced
- Bias or variance? The signature is in the data
- One split, one opinion
- K-fold: every row takes a turn
- CV, live: ranking the polynomials
- Real datasets arrive over-dressed
- Two features, fitted separately and together
- When OLS breaks in real life
- The memo's model, computed
- The intuition: a weight is a claim
- What's most likely? The row count decides
- Two candidate fits, by hand
- Ridge: tax the squared weights
- Ridge by hand: the slope pays tax
- Sweeping λ: the line surrenders gracefully
- What ridge is for: ask it a real question
- Ridge, live: error falls, weights shrink
- Why not plain OLS? Watch the weights swing
- Lasso, live: counting the survivors
- Lasso by hand: the slope pays half
- Ridge or lasso? The Dubai taxi test
- L1 or L2? Experiment one — our seven columns
- Experiment two — tenure & orders, the correlated pair
- The practice checklist
- The memo, answered — live
- Lab close: the degree-10 blowup

### W4L8 - Ensemble Learning & Random Forests  (48 slides)
- The data: predict a player's rating
- A tree fitted to data
- How a tree measures a question: Gini and entropy
- The best split: try every cut on both features
- The winner, drawn
- Our tree, grown on six rows — four levels deep
- Trees on real data: memorization, measured
- Same data, different sample — different tree
- Part II — Ensembles
- The fix: ask many, average
- Bootstrapping: dice, rows, repeats
- Bagging: bootstrap + aggregating
- Part III — Random Forests
- Bagging vs random forest — the one difference
- Growing one forest tree
- Every split gets a feature lottery
- Step 2 — the tree grows on
- Build a lot of trees — that's the forest
- OOB: the free validation set
- Forest vs tree, measured — OOB included
- Tuning the forest, live
- Random forests: the trade-offs
- Feature importance — the explainability answer
- Why is Distance the important one? (the real-estate table)
- The verdict: the noise floor, live
- Part IV — Boosting
- Boosting: learn from mistakes, one step at a time
- The demo data: one real column, in code
- Step 1 — start at the mean
- Step 2 — a small tree fits the leftovers
- Step 3 — add it on
- Steps 4…300 — repeat, with small steps
- The engine underneath: gradient descent
- Global vs local minima — where you start matters
- AdaBoost: the hard rows get a bigger voice
- Boosting on our data — and when to stop
- Lab close: boosting the grade — and the spend

## Week 5

### W5L10 - Hierarchical Clustering  (45 slides)
- Reminder — centroid-based: k-means, step 0a
- k-means, step 1 — relocate the centroids
- k-means, step N — nothing moves: converged
- Reminder — density-based: DBSCAN, the setup
- DBSCAN's three roles: core, border, outlier
- What DBSCAN sees: the density map
- Reminder — model-based: GMM, step 0a
- GMM, step 0b — assign by likelihood
- GMM, step 1b — look up every point's membership
- GMM, step 1c — reassign: the colors shift
- GMM, step N — converged distributions
- Why hierarchical, then?
- The whole story in one picture
- Step 0 — every point is its own cluster
- Step 1 — merge the closest pair
- Step 2 — the rows merge: scan again
- Step 3 — tight pairs lock in early
- Step 4 — clusters absorb clusters
- Step 5 — the super-clusters reach
- Step 6 — one cluster; the journey was the answer
- The tree, read
- Meet the 24
- Scale first — watch the distances change
- The proximity matrix, real size
- Live: 23 merges, one tree
- The board's tree — 24 customers, ward linkage
- “Close” needs a number: three distances
- Linkage: distance between clusters
- And the segments are…

## Week 6

### W6L11 - Support Vector Machines  (39 slides)
- (a) Creating the target column
- (b) Four customers move to test — pick your fence
- Soft margins: pay for mistakes instead
- Two dimensions: quiz
- Support vectors: the fence touches only a few
- The geometry, in plain words
- The price of a mistake, live
- No straight fence works here
- Lift the data: fouls → fouls²
- The kernel trick — lift without lifting
- The kernel menu
- Same data, four fences
- The four kernels on real customers
- The bake-off, drawn — who misses which customer
- The board's fence, live
- Many classes: the question
- One vs all — k fences, highest score wins
- Green wins
- The tally
- The tiers, live
- How one-vs-one looks in code — and on a map
- SVR — the same machinery, for numbers
- When SVM, when not

### W6L12 - Gradient Boosting Machines & XGBoost  (60 slides)
- Today — four stops
- One tree: nested questions, total confidence
- The forest fix: ask many, average
- Boosting's answer: sequence, not parallel
- Why “gradient”? Follow the slope
- Part 0 in one breath
- The scouting table: 20 players
- Four candidate stumps, scored
- Stump 1: Age ≤ 22.5
- The amount of say
- Our stump on the curve
- Why e to the alpha?
- Scale, then normalize
- Normalize — the next stump's table
- Stump 2: the reweighted search
- Keep boosting
- The final vote
- Part 1 in one breath
- New target, same 20 players: the rating
- The leftovers
- prediction: 65.75
- Learning rate: take the small step
- The loop
- Trace one row through the loop
- Round by round, the leftovers shrink
- Watch the error distribution shrink
- The fit snaps to the data
- Residuals are the gradient
- By hand: ten houses (the lab, live)
- Part 2 in one breath
- What XGBoost adds
- Similarity: how much do the leftovers agree?
- Gain — and the price of a split
- Leaf values: doubt, built in
- Second-order steps (the short version)
- The churn showdown
- The small differences that matter
- The dials, honestly
- Overfitting, watched live
- Honest numbers: leakage beats boosting
- Part 3 in one breath
- Three families, one table
- The architecture
- The leakage trap
- The warehouse leaderboard
- Part 4 in one breath

## Week 7

### W7L13 - Neural Networks I  (39 slides)
- The method shelf so far
- From biology to arithmetic
- The perceptron
- Step 1 — the data arrives
- Step 2 — weights scale each input
- Step 3 — the weighted sum
- Step 4 — the activation decides
- The whole table, no training
- A perceptron is a straight line
- Training one neuron: Hebb's rule
- Row 3 fires wrongly — the weights move
- The learned model, tested
- The fix, applied: nine weights settle XOR
- Activation functions: the shortlist
- The wider zoo (don't memorize it)
- Same inputs, bent outputs
- Stack them: the network
- The signal and the window
- Attempt 1 — build the fit by hand
- Assembling the tent
- Attempt 2 — the real dip meets the net
- The forward pass, by hand (day 10)
- Epoch 1 across the window
- What each neuron contributes
- Let it train
- Swap the switch, keep the skeleton
- Under the hood: the learning loop
- The lab menu (after the break)

### W7L14 - Neural Networks II  (49 slides)
- Reminder: the perceptron
- Reminder: activation functions
- Data: case 1 — a relay of two scatters
- Linear + linear: substitute
- Relay one change through the chain
- The chain rule
- The chain rule, non-linear leg — worked
- The slope now depends on where you stand
- Strategy 1 — measure everything (hot & cold)
- Strategy 1 verdict — expensive, and still approximate
- The measured map, read with slopes
- Strategy 2 — ask the derivative where slope = 0
- Worked: differentiate the SSR SSR = (a·x1 − 0.33)² + (a·x2 − 2.66)² + (a·x3 − 3.5)² + (a·x4 − 4.5)²
- Gradient Descent: step 1
- Steps 2, 3, … N — the ball rolls to the bottom
- Gradient Descent: Learning rate — all four
- One chart, four learning rates
- Too many equations — go stochastic
- SGD: single point per step
- SGD: mini-batch per step
- Two knobs? Meet the gradient
- The gradient descent algorithm
- Backpropagation
- The case net, and the knob we start with
- The fit is bent wrong, not just shifted
- The loss for one bias
- The chain, term by term
- Every parameter gets its own chain

## Week 8

### W8L15 - Autoregression using ANNs  (47 slides)
- read detect build judge
- What is a time series?
- The four components of every series
- Visualization in finance
- Trend: the long swing
- The moving average
- Reading the MA: a trend detector
- Seasonality: the repeating swing
- Seasonal decomposition
- The decomposition detector
- The ACF: correlation with your own past
- ACF on the two sales files
- ACF → the model's window
- Autoregression: regression on your own past
- Stationarity: the rule must hold every day
- The lag matrix
- Split in time — never shuffle
- Baselines first
- From AR(p) to the AR-NN
- The MLP autoregressor
- Choosing p (and k): measure, don't guess
- Walk-forward validation
- Honest results: financial returns
- The honest scoreboard: Bazario revenue
- Looking further ahead: recursive forecasting
- Beyond the lags: exogenous inputs (NARX)
- NeuralProphet: the decomposable deep forecaster
- When ANNs, when classical
- Pitfalls (each one has ended a real project)

### W8L16 - Deep Learning  (29 slides)
- Why Deep Learning?
- The Evolution to "Deep"
- Deep Learning Models
- Unsupervised Deep Learning Models
- Multi-Layer Perceptrons (MLPs)
- What is Unsupervised Learning?
- Why Unsupervised Deep Learning?
- Autoencoders (AEs)
- Core Architecture: Encoder & Decoder
- Dimensionality Reduction
- Denoising Autoencoders
- Self-Organizing Maps (SOMs)
- Competitive Learning & Topology Preservation
- SOM Architecture: The Neuron Grid
- Competition & Best Matching Unit (BMU)
- Numerical Examples
- Cooperation & Adaptation
- Weight Update Step
- Applications

## Week 9

### W9L17 - Deep Learning Vanishing gradient problem  (28 slides)
- Neural Network Types
- The Evolution to "Deep"
- Deep Neural Networks breakthrough
- Vanishing gradient problem
- GRADIENT DESCENT METHOD
- Computing the gradient via the chain rule for the
- Layers do not learn at the same speed Unstable gradients
- Solution – Layer-wise Unsupervised Pre-training
- Autoencoder
- Activation Function
- Training Networks
- Weight Initialization
- low mid high-level features in deep learning
- Overfitting & Underfitting
- Regularization
- Dropout Regularization
- Batch Normalization

### W9L18 - Convolutional Neural Network  (27 slides)
- Introduction
- The Visual Cortex
- The Convolution Layer
- Convolutional Features
- Filters as Learnable Feature Detectors
- Feature Detector
- Hyperparameters: Stride and Padding
- Stride in CNN
- The Activation Layer
- Pooling Layers
- Fully Connected (FC) Layer
- Assembling a Classic CNN Architecture
- Convolutional Deep Nets
- The Training Process
- Landmark Architectures
- AlexNet (2012)
- VGGNet (2014)

## Week 10

### W10L19 - Attention-Based Models  (29 slides)
- self-attention mechanism analogy
- The Core Innovation: Self-Attention
- Example
- Self-Attention: Query, Key, and Value Concepts
- Attention Score Computation: The Process
- Softmax: Apply a softmax function to the scaled scores. This converts the scores into probabilities
- Scaled Dot-Product Attention
- Transformers are Order-Agnostic
- Positional Encoding
- Multi-Head Attention: Capturing Diverse Relationships
- Major Attention-Based Models & Architectures
- The "Attention Is All You Need" paper introduced a full Encoder-Decoder
- The Transformer Family: A Taxonomy
- Encoder-only Models
- Use Cases for Encoder-only Models
- Decoder-only Models
- Use Cases for Decoder-only Models
- Encoder-Decoder Models
- “The Transformers" or "Sequence-to-Sequence (Seq2Seq) Models.“
- Fine-tuning for Downstream Tasks

### W10L20 - Recurrent Neural Networks (RNNs)  (38 slides)
- Artificial Neural Networks Review
- Feed Forward ANN Review
- What is RNN?
- Hidden State Computation
- Memory in RNN
- RNN – mapping sequences
- Training an RNN
- Short Memory Problem
- Long-Distance Dependencies
- LSTM Long Short-Term Memory
- LSTM Structure
- LSTM Gates
- LSTM Cell

## Week 12

### W12L21 - Reinforced Neural Networks  (29 slides)
- Foundations of Reinforcement Learning
- Core Components
- REWARDs
- Q Table
- The Goal: Maximize Cumulative Reward
- Reinforcement Learning Demo
- Initial Setup
- A Single Move
- The Calculation
- Updated Q-Table
- Formalizing the Problem: MDPs
- Value Functions
- Action-Value Function (Qπ(s,a)): The expected return starting from state s, taking action a, and then following policy
- The Bellman Expectation Equation
- Value-Based Learning
- The Q-Learning Update Rule
- The Bellman Optimality Equation
- The Problem with Q-Tables
- Neural Networks in RL
- Deep Q-Networks (DQN)
- Policy-Based Learning

## Week 13

### W13L22 - Advanced Reinforcement Learning Architectures  (27 slides)
- Q Table
- limitation of Q-table
- Lack of Generalization
- Data Inefficiency
- Foundations of Deep RL
- Research Example
- From Tabular to Approximate RL
- Deep Q-Networks (DQN): The Breakthrough
- High Correlation
- CNN Model Unstable Training
- DQN Core Concepts: Stability
- The DQN Improvements
- Policy Gradient
- Policy Gradient Theorem & REINFORCE
- AI Agents
- DeepMind's AlphaGo
- AlphaGo
- OpenAI Five (Dota 2) & AlphaStar (StarCraft II)
- Robotic Arm Manipulation
- Data Center Cooling (Google)
