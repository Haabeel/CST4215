# ML Course Study Roadmap

Dec 1, 2026 · @Haabeel

## How to use this

Work through the 11 phases in order; each builds on the ones before it, so the order is by dependency, not strictly by week. Tick items off as you go.

- **\[Quiz\]** likely quiz material: definitions, comparisons, small calculations
- **\[Hackathon\]** you will use it hands-on
- **\[Skim\]** read the headings only

The quiz scope is unknown, so treat every week as fair game. If time is short:

- **Hackathon first:** Phases 2, 5 and 6, plus the validation items in Phase 9 if the data has dates.
- **Quiz first:** every \[Quiz\] item, then the formula sheet near the end. A 20-minute quiz rewards fast recall.

## Phase 1: The big picture (W1L1b) \[Skim\]

- [ ] Analysis vs analytics; the ladder: descriptive → diagnostic → predictive → prescriptive \[Quiz\]
- [ ] ML vs AI
- [ ] Supervised vs unsupervised vs reinforcement learning; what a label is \[Quiz\]
- [ ] Scenarios 5 and 11 ("90% accurate", "when NOT to use ML"): good MCQ traps

Skim: GenAI, job roles, skill market, the other scenarios.

## Phase 2: Data preparation (W1L2 → W2L3) \[Hackathon\] \[Quiz\]

- [ ] Structured vs semi-structured vs unstructured; measurement scales: nominal, ordinal, interval, ratio
- [ ] EDA and the five data-quality checks
- [ ] Cleaning: missing values (ask why first), duplicates, inconsistent categories, numbers as text, impossible values, dates
- [ ] Outliers and noise: see them, detect them, cap them
- [ ] Encoding: label vs ordinal vs one-hot, and when to use each \[Quiz\]
- [ ] Scaling: min-max normalisation vs z-score standardisation, and when to pick each \[Quiz\]
- [ ] Train/validation/test split, stratification, k-fold cross-validation \[Quiz\]
- [ ] Leakage: the most important hackathon habit \[Hackathon\] \[Quiz\]
- [ ] Try ydata-profiling and missingno for fast EDA \[Hackathon\]

Skim: failure stories and the rest of the tool tour.

## Phase 3: Statistics and probability (W2L4a → e) \[Quiz\]

- [ ] Central tendency: mean, median, mode; why the mean misleads on skewed data
- [ ] Spread: variance, standard deviation, quartile deviation, standard error
- [ ] Correlation r, from −1 to 1
- [ ] Distributions: Bernoulli, Binomial, Poisson, Exponential, Normal (68–95–99.7), lognormal
- [ ] Probability: marginal, joint, conditional, probability trees, independence
- [ ] Hypothesis testing: confidence intervals, t-test, p-value vs α, A/B testing
- [ ] Bayes' theorem: name every part; Monty Hall
- [ ] Naive Bayes: score a small example by hand

## Phase 4: Features (W3L5a → W3L5b)

- [ ] Feature engineering: building features, interactions, transforms for skewed data \[Hackathon\]
- [ ] Feature selection: filter (mutual information, correlation) vs embedded \[Hackathon\]
- [ ] Curse of dimensionality
- [ ] PCA: centre → best-fit line → eigenvectors and eigenvalues → PC2 onward → scree plot → loadings \[Quiz\]

## Phase 5: Regression (W3L6a → W4L7)

- [ ] OLS as minimising squared loss; scoring with MSE, RMSE, R² \[Quiz\]
- [ ] Bias vs variance (underfitting vs overfitting): returns in every later phase \[Quiz\]
- [ ] Polynomial regression; choosing the degree with cross-validation
- [ ] Multicollinearity: why OLS breaks on correlated features
- [ ] Ridge (L2) vs Lasso (L1) and λ; Lasso zeroes weights, so it selects features \[Quiz\]

## Phase 6: Trees and ensembles (W4L8 + W6L12 together) \[Hackathon\] \[Quiz\]

- [ ] Decision trees: Gini vs entropy, choosing splits, why deep trees memorise
- [ ] Bootstrapping → bagging → random forest; the one difference (random feature subset per split)
- [ ] Out-of-bag (OOB) error and feature importance
- [ ] AdaBoost: amount of say, reweighting rows
- [ ] Gradient boosting: fitting residuals, learning rate
- [ ] XGBoost: similarity score, gain, regularisation, main tuning settings
- [ ] Trees vs bagging vs boosting comparison \[Quiz\]

For tabular hackathon data, start with random forest or XGBoost.

## Phase 7: SVM and clustering (W6L11, W5L10)

- [ ] SVM: margins, support vectors, soft margin (C) \[Quiz\]
- [ ] Kernel trick and the main kernels \[Quiz\]
- [ ] One-vs-rest vs one-vs-one; SVR
- [ ] Clustering recap: k-means, DBSCAN (core, border, outlier), GMM \[Quiz\]
- [ ] Hierarchical clustering: agglomerative merges, reading a dendrogram, distances, linkage, scale first \[Quiz\]

## Phase 8: Neural networks (W7L13 → W7L14 → W9L17)

- [ ] Perceptron: weighted sum → activation; why one perceptron can't learn XOR \[Quiz\]
- [ ] Activation functions: the shortlist (skim the wider zoo)
- [ ] Multi-layer perceptron and the forward pass by hand
- [ ] Chain rule → gradient descent → learning rate → SGD vs mini-batch \[Quiz\]
- [ ] Backpropagation
- [ ] Training deep nets: vanishing gradients, weight initialisation, over/underfitting \[Quiz\]
- [ ] Regularisation, dropout, batch normalisation \[Quiz\]

## Phase 9: Time series and sequence models (W8L15 → W10L20)

- [ ] Components: trend, seasonality, noise; moving average; decomposition
- [ ] ACF and stationarity
- [ ] Autoregression: lag matrix, choosing p, neural network autoregressor \[Hackathon\]
- [ ] Split by time (never shuffle), baselines first, walk-forward validation \[Hackathon\] \[Quiz\]
- [ ] RNN: hidden state, short-memory problem \[Quiz\]
- [ ] LSTM: structure and gates \[Quiz\]

Skim: NARX, NeuralProphet.

## Phase 10: Deep architectures (W8L16, W9L18, W10L19)

- [ ] Autoencoders: encoder/decoder, dimensionality reduction, denoising
- [ ] Self-organising maps: competition, best-matching unit, neighbourhood, weight update
- [ ] CNN: convolution and filters, stride and padding, pooling, fully connected layer \[Quiz\]
- [ ] AlexNet (2012) and VGGNet (2014) by name and year
- [ ] Attention: query, key, value; scaled dot-product and softmax \[Quiz\]
- [ ] Positional encoding; multi-head attention \[Quiz\]
- [ ] Encoder-only vs decoder-only vs encoder-decoder transformers, one use each \[Quiz\]

## Phase 11: Reinforcement learning (W12L21 → W13L22)

- [ ] Agent, state, action, reward, policy; the Q-table
- [ ] Q-learning update rule: do one update by hand \[Quiz\]
- [ ] MDPs, value functions, Bellman expectation vs optimality equations
- [ ] Why Q-tables don't scale → DQN (experience replay, target network)
- [ ] Policy gradient and REINFORCE

Skim: AlphaGo, OpenAI Five, robotics, data-centre cooling.

## Quiz formula sheet

These are the standard forms, written from general knowledge rather than your slides. Check the notation against your lectures.

**Min-max normalisation and z-score standardisation**

```latex
x' = \frac{x - x_{min}}{x_{max} - x_{min}} \qquad z = \frac{x - \mu}{\sigma}
```

**Standard error of the mean**

```latex
SE = \frac{s}{\sqrt{n}}
```

**Conditional probability and Bayes' theorem** (posterior = likelihood × prior / evidence)

```latex
P(A \mid B) = \frac{P(A \cap B)}{P(B)} \qquad P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}
```

Independence means P(A ∩ B) = P(A) × P(B).

**Gini impurity and entropy** (p\_i = share of class i in the node)

```latex
Gini = 1 - \sum_i p_i^2 \qquad H = -\sum_i p_i \log_2 p_i
```

**Ridge vs Lasso loss**

```latex
\text{Ridge: } \sum (y - \hat{y})^2 + \lambda \sum w^2 \qquad \text{Lasso: } \sum (y - \hat{y})^2 + \lambda \sum |w|
```

**R²**

```latex
R^2 = 1 - \frac{SS_{res}}{SS_{tot}}
```

**AdaBoost amount of say** (error = total weight of misclassified rows)

```latex
\alpha = \tfrac{1}{2} \ln \frac{1 - error}{error}
```

**Gradient descent step** (η = learning rate)

```latex
w \leftarrow w - \eta \, \frac{\partial L}{\partial w}
```

**CNN output size** (input W, filter F, padding P, stride S)

```latex
O = \frac{W - F + 2P}{S} + 1
```

**Scaled dot-product attention**

```latex
\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right) V
```

**Q-learning update** (α = learning rate, γ = discount)

```latex
Q(s,a) \leftarrow Q(s,a) + \alpha \left[ r + \gamma \max_{a'} Q(s',a') - Q(s,a) \right]
```

## Gaps in the material

- [ ] Week 11 is missing; check whether it was a reading week
- [ ] W1L1a is missing (only W1L1b is listed)
- [ ] W5L10 recaps k-means, DBSCAN and GMM, so the lecture that first taught them (probably L9) is likely missing
- [ ] Autoencoders appear in Weeks 1, 8 and 9; learn them once, in Phase 10
