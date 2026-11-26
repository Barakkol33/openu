# Data Science in Python — Hands-on Notes

A practical tour of data science with Python: pandas and visualization, clustering and regression, classifiers, neural networks and NLP — from the vocabulary up to modern embeddings and transformers.
Assumes solid Python; language basics are skipped.

**The notes live in notebooks that actually run.** Every table, number and figure in them is produced live from public datasets — nothing is pasted. Outputs are stored, so they read without re-running. Each dataset is downloaded from its original publisher on first use (see [`public_data.py`](public_data.py)).

---

# Introduction — the ideas and the vocabulary

Read this once before the notebooks. It is the shared vocabulary all the notebooks assume, in plain words, with pointers to where each idea is demonstrated.

## What this is all for

Every technique here does one of three jobs:

1. **Describe** — what is in this data? (parts 2–3)
2. **Predict** — given what I have seen before, what is the answer for this new case? (parts 4–6)
3. **Discover** — is there structure in here that nobody labelled? (part 4)

The recurring shape is always the same: **a table goes in, a decision comes out.** A table of biopsy measurements → is this tumour malignant? A table of flower measurements → which species? Pixels → which digit? A film review → positive or negative?

## How the data looks

Almost everything here is one rectangular table:

|       | sepal length | sepal width | petal length | petal width | class           |
| ----- | ------------ | ----------- | ------------ | ----------- | --------------- |
| **0** | 5.1          | 3.5         | 1.4          | 0.2         | Iris-setosa     |
| **1** | 4.9          | 3.0         | 1.4          | 0.2         | Iris-setosa     |
| **2** | 7.0          | 3.2         | 4.7          | 1.4         | Iris-versicolor |

- Each **row** is one thing you measured — a flower, a patient, a review, an image. Called a **sample**, **observation**, **record**, or **data point**. `n` of them.
- Each **column** is one measured property. Called a **feature**, **attribute**, **variable**, or **dimension**. `d` of them.
- One special column is the **answer** you want to predict. Called the **label**, **class**, **target**, or **y**. It is not a feature.

By near-universal convention the features go in a matrix called **`X`** (shape `n × d`) and the answers in a vector called **`y`** (length `n`). Every sklearn call in the notebooks is `model.fit(X, y)`.

Two things that trip people up:

- **`d` is the "number of dimensions", and it gets large fast.** The biopsy table has 30 features, so each sample is a point in 30-dimensional space. An 8×8 digit image has **64** features — one per pixel. A bag-of-words review has **2,000**. You cannot picture those spaces; that is precisely why part 3 spends its time on reducing dimensions so you can look at them.
- **The "feature space" is where the algorithms live.** Talking about points being _close_ to each other, or a boundary _separating_ them, always means in that d-dimensional space — never on the screen.

## Supervised vs unsupervised, classification vs regression

The first question about any task is **do I have the answers for my examples?**

|                    | You have labels                     | You don't                                                    |
| ------------------ | ----------------------------------- | ------------------------------------------------------------ |
| **Name**           | **supervised** learning             | **unsupervised** learning                                    |
| **Goal**           | learn the mapping features → answer | find structure with no answer to aim at                      |
| **In these notes** | parts 5–7                           | part 4 (clustering), part 3 (dimensionality reduction)       |

Supervised splits again by **what kind of answer** you want:

- **Classification** — the answer is one of a fixed set of **categories**. Malignant or benign. One of three iris species. One of ten digits. Positive or negative review. The output is a _label_, and "how wrong" is not really a question — you were either right or you weren't.
- **Regression** — the answer is a **number** on a continuous scale. The price of a house, tomorrow's temperature, life expectancy. Here "how wrong" _is_ the question, measured as a distance from the true value.

The same underlying method often has both forms, which is why the libraries pair them up: `DecisionTreeClassifier` / `DecisionTreeRegressor`, `SVC` / `SVR`, `MLPClassifier` / `MLPRegressor`.

Unsupervised splits into:

- **Clustering** — group the samples so that similar ones land together (`KMeans`, `GaussianMixture`, agglomerative clustering).
- **Dimensionality reduction** — describe the same samples with fewer features while keeping what matters (`PCA`, manifold learning).

## What a "model" actually is

A **model** is a function with adjustable numbers inside it. That is the whole idea.

- The adjustable numbers are the **parameters** (also **weights**, and in a network also **biases**). _The algorithm sets these from your data._ A straight line `y = ax + b` has two; a small neural network has thousands.
- **Training** (or **fitting**, or **learning**) = searching for parameter values that make the model agree with the training examples.
- The settings _you_ choose before training — how many clusters, how deep the tree, how many hidden units, `alpha` — are **hyperparameters**. Nothing learns those; you pick them, measure the result, and pick again.
- An **algorithm** is the recipe (K-means, back-propagation). A **model** is what you get after running the recipe on your data. Loosely used interchangeably, but the distinction matters when someone says "the model is wrong" — often the algorithm is fine and the hyperparameters are bad.

Every model in the notebooks wears the same three-method interface:

```python
model.fit(X, y)        # learn the parameters from data
model.predict(X_new)   # apply what was learned to new samples
model.score(X, y)      # how well does it do on this data?
```

### Hyperparameters — the knobs you turn yourself

The distinction is worth getting straight, because it decides *who* is responsible for a number:

|  | **Parameters** | **Hyperparameters** |
| --- | --- | --- |
| Who sets them | the algorithm, from your data | **you**, before training starts |
| When | during `fit()` | before `fit()` — they're the arguments to the constructor |
| How many | few to millions | usually a handful |
| Example | the slope and intercept of a fitted line; a network's weights | `n_clusters=4`, `max_depth=5`, `alpha=0.1`, `k=15`, `kernel='rbf'` |
| If it's wrong | more training may fix it | **no amount of training fixes it** — you must change it and refit |

In code the split is visible at a glance:

```python
model = KMeans(n_clusters=4)   # <- hyperparameter: you decided there are 4 groups
model.fit(X)                   # <- parameters: the algorithm works out where the 4 centres go
model.cluster_centers_         # <- the learned parameters
```

**Why they matter so much:** hyperparameters control **how flexible the model is allowed to be**, which is the same thing as controlling overfitting. A tree with `max_depth=2` cannot memorize; one with no limit will. So most of the ones you meet in these notes are really the same knob wearing different clothes:

| Hyperparameter | Where | Turning it up means |
| --- | --- | --- |
| `n_clusters` / `n_components` | K-means, GMM, PCA | more groups / more retained dimensions |
| `k` (neighbours) | KNN | **smoother** boundary — more neighbours vote |
| `max_depth`, `n_estimators` | trees, forests | deeper = more flexible; more trees = more averaging |
| `alpha` | MLP, ridge | **less** flexible — it penalizes complexity |
| `C` | SVM | **more** flexible (it's the inverse of `alpha`'s logic — a classic source of confusion) |
| `gamma` | SVM with `rbf` | each point's influence stays more local |
| `learning_rate`, `max_iter` | neural networks | bigger correction per step / more training rounds |

**How to choose them — the honest procedure.** You cannot compute the right value, and you must not pick it by looking at the test set. So:

1. Try several values.
2. Score each one on a **validation set** (or by cross-validation), never on the training data and never on the test set.
3. Keep the winner, then report its score **once** on the untouched test set.

Doing this by hand is what most of parts 4–6 show (the alpha sweeps, the `k` sweeps, the tree-depth sweeps). `sklearn` automates it with `GridSearchCV` / `RandomizedSearchCV` — neither is used in the notebooks, and adding one to a real project is cheap and makes the tuning honest.

**The trap:** if you tune hyperparameters against your test set, that set has become training data and its score is no longer an estimate of anything. This is the most common way a good-looking result turns out to be meaningless.

## Prediction, and the only thing that counts: generalization

A model that answers correctly on the examples it was trained on has proved nothing — it could simply have memorized them. **The goal is always performance on data the model has never seen.** That single sentence generates most of the practices below.

- **Training set** — the samples used to fit the parameters.
- **Test set** — samples held back, used _once_, to estimate real performance. Typically 20–33 %.
- **Validation set** — a third slice used while you are still tuning hyperparameters, so the test set stays untouched and honest.
- **Cross-validation** — split into k parts (usually 5), train k times each time holding out a different part, average the scores. Better than one split, because a single split can be lucky. Demonstrated in the TF-IDF section of [`7-nlp.ipynb`](7-nlp.ipynb).
- **Shuffle before splitting.** Datasets often arrive sorted by class — the iris file does. Split it unshuffled and your training set is missing an entire species.

## Overfitting and underfitting

The central pathology of the whole field, and it is easy to state:

- **Underfitting** — the model is too simple to capture the pattern. It does badly on training data _and_ on test data. Fix: more capacity, better features.
- **Overfitting** — the model is flexible enough to memorize the training samples, noise included. It does **great on training data and badly on test data**. Fix: less capacity, more data, regularization.

**How to detect it — the only reliable way:** compare the two scores.

| train    | test     | reading                                |
| -------- | -------- | -------------------------------------- |
| 0.65     | 0.63     | underfitting — too simple              |
| 0.95     | 0.93     | healthy — the gap is small             |
| **1.00** | **0.68** | **overfitting** — memorized the sample |

Related vocabulary:

- **Capacity / complexity** — how intricate a pattern the model can express. A deeper tree, more hidden units, a higher-degree polynomial all mean more capacity.
- **Regularization** — deliberately penalizing complexity to force a simpler model. In these notes that is the **`alpha`** parameter (neural networks) and **`C`** (SVM, where it works the other way round: _lower_ C = more regularization).
- **Bias–variance** — the classic framing. **Bias** = error from the model being too rigid to fit reality (underfitting). **Variance** = error from the model reacting to the particular sample you happened to draw (overfitting). Reducing one usually raises the other; you are looking for the middle.

Seen concretely in [`5-supervised-learning.ipynb`](5-supervised-learning.ipynb) (a decision tree deepened one level at a time, until the regions grow thin fingers around single points) and [`6-neural-networks.ipynb`](6-neural-networks.ipynb) (train 0.93 vs test 0.68).

## Statistics vocabulary you need, and no more

**Summarizing one column**

| Term                         | Plain meaning                                                                 | Watch out for                                                                |
| ---------------------------- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| **mean** / **average**       | add everything up, divide by how many                                         | a single extreme value drags it a long way                                   |
| **median**                   | the middle value when sorted                                                  | barely moves when one value is extreme — often the honest summary            |
| **mode**                     | the most frequent value                                                       | the only one that works for categories                                       |
| **standard deviation (std)** | typical distance of a value from the mean — "how spread out"                  | near-zero std = the feature is nearly constant, so it carries no information |
| **variance**                 | std squared. Same idea, different units                                       | "explained variance" in PCA is this quantity                                 |
| **percentile / quartile**    | the value below which x % of the data falls; quartiles are the 25th/50th/75th | the middle 50 % (25th→75th) is what a box plot's box shows                   |
| **distribution**             | the shape of "which values are common"                                        | two datasets can share a mean and look nothing alike                         |
| **skew**                     | the distribution leans to one side                                            | if **mean > median**, there is a tail of large values pulling the mean up    |

**Averaging deserves its own note**, because it appears in three different roles here: as a _summary_ (mean of a column), as a _mechanism_ (K-means recomputes each cluster centre as the mean of its members; a random forest averages 100 trees to cancel their individual overfitting), and as a _trap_ (averaging away exactly the variation you were looking for).

**Outliers** — samples far from the rest.

- They may be **errors** (a typo, a broken sensor, a sentinel value like `0` meaning "unknown") — find and fix these.
- They may be **real and important** — the fraudulent transaction, the malignant tumour. Deleting them can delete the phenomenon.
- Methods differ wildly in sensitivity: the **mean** and **K-means** are pulled hard by outliers, the **median** and tree-based methods barely notice.
- Practical rule: **look at them before deciding.** A swarm plot or a box plot shows you how many and how far out.

**Missing data** — shown as `NaN` ("not a number").

- Options: drop the row (`dropna`), drop the column, or fill it in (**imputation** — usually with the column's mean or median).
- A value can be missing _and_ meaningful: in part 2, groups with fewer than 50 members get set to `NaN` deliberately, because the number exists but is not a valid basis for a statistic.
- Watch the side effect: introducing `NaN` turns an integer column into floats, since `NaN` is a floating-point value.

**Relationships between two columns**

- **Correlation** — do these two features rise and fall together? **Pearson** measures straight-line agreement, from `−1` (perfectly opposite) through `0` (unrelated) to `+1` (perfectly in step). **Spearman** and **Kendall** use ranks instead, so they also catch curved-but-consistent relationships.
- **Two features correlated at 0.99 are one feature in disguise** — keep one; the second only adds work. This is most of what part 3's heat map is for.
- **Correlation is not causation.** Ice-cream sales correlate with drownings; the summer causes both. Nothing in these notes establishes causation.

**Getting features onto the same scale**

- **Normalization / standardization / z-scores** — subtract each column's mean and divide by its std, so every column ends up with mean 0 and std 1. A z-score of `+1.5` means "one and a half standard deviations above average _for this feature_".
- **Why it is not optional:** if `area` runs to 2,500 and `concavity` to 0.4, then any method based on distance (clustering, KNN, SVM, neural networks) is effectively deciding on `area` alone — the other feature cannot compete numerically. `StandardScaler` does it in one line.

## Judging a result

- **Accuracy** — the fraction of predictions that were right. The obvious measure, and the most misleading one on its own.
- **Baseline** — what you would score by doing something trivial, like always answering the majority class. If 63 % of tumours are benign, "always benign" scores 63 %. **Every accuracy must be read against its baseline.**
- **Confusion matrix** — a table of true class vs predicted class. The diagonal is what you got right; the off-diagonal cells tell you _which_ mistakes you make, which is the part you can act on ("it confuses 1 with 8", "it missed one malignant tumour").
- **Precision** — of the cases I flagged, how many were genuinely positive. **Recall** — of the genuinely positive cases, how many did I catch. **F1** — their harmonic mean, for when you want one number. Which of them matters depends entirely on which error is more expensive: a missed tumour is not the same as a false alarm.
- **R²** — for regression. `1` = perfect fit, `0` = no better than predicting the mean of `y`. Returned by `.score()` on every regressor.
- **Loss / error function** — the number the training process is actively trying to make small. A **loss curve** that falls and then flattens is a healthy training run.
- **Class imbalance** — one class far more frequent than another. Wrecks accuracy as a measure and biases many models toward the common class.

## Practices that separate a result from a mistake

1. **Look at the data before modelling.** Parts 2–3 exist for this. `describe()`, then plots. Most real problems (wrong scales, missing values, sorted files, sentinel values) are visible here and invisible later.
2. **Never evaluate on your training data.** Split, or cross-validate.
3. **Beware leakage.** If a feature secretly encodes the answer, your accuracy will be wonderful and worthless. The clearest case here: the tweet dataset was collected by searching for `:)` and `:(`, so a classifier that reads emoticons scores 99 % and has learned nothing about sentiment ([`7-nlp.ipynb`](7-nlp.ipynb), Example 3).
4. **Check the most informative features.** If the top feature is a proxy for the label, go back to step 3.
5. **Read the mistakes, not just the score.** Print the misclassified samples.
6. **Fix the randomness while developing** — `random_state=0` / `np.random.seed(0)`. Otherwise you cannot tell an improvement from a lucky shuffle.
7. **Prefer vectorized operations to loops** over rows. In part 2 this is a several-hundred-fold difference, not a style preference.
8. **Normalize before any distance-based method.**
9. **Do not trust one number.** Pair it with a baseline, a second metric, and a picture.

## Terms you will meet in the notebooks

| Term                                 | One line                                                                                                           |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| **corpus**                           | a dataset made of text documents (part 7)                                                                       |
| **token**                            | one unit of text after splitting — usually a word, sometimes a word-piece                                          |
| **bag of words**                     | represent a document by which words it contains, ignoring order                                                    |
| **one-hot encoding**                 | turn a category into a set of 0/1 columns, one per possible value                                                  |
| **feature engineering**              | inventing better input columns by hand — often worth more than a better algorithm                                  |
| **decision boundary**                | the surface in feature space where the model's answer changes from one class to another                            |
| **decision map**                     | the picture of those regions, made by predicting on a grid and colouring it (used from part 4 onward)           |
| **centroid / seed / cluster centre** | the representative point of a cluster                                                                              |
| **iteration / epoch**                | one pass of the training loop                                                                                      |
| **learning rate**                    | how big a correction each training step makes                                                                      |
| **convergence**                      | the point where further training stops changing anything                                                           |
| **kernel**                           | a trick that lets a linear method draw curved boundaries by implicitly working in a higher-dimensional space (SVM) |
| **ensemble**                         | combining several models and averaging them — e.g. a random forest                                                 |
| **inference / prediction**           | using a trained model on new data                                                                                  |
| **ground truth**                     | the real answer, against which predictions are compared                                                            |
| **imputation**                       | filling in missing values                                                                                          |
| **dimensionality reduction**         | describing the same samples with fewer features                                                                    |
| **notation**                         | `X` features, `y` labels, `n` samples, `d` features, `k` clusters or neighbours                                    |

---

# The notebooks

| File                                                             | Covers |
| ---------------------------------------------------------------- | ------ |
| [`1-2-3-basics.ipynb`](1-2-3-basics.ipynb)                       | Python & Jupyter tooling (profiling, debugging) · pandas · visualization & dimensionality reduction (PCA, manifold learning, plotly) — **plus a general cheatsheet** (numpy / pandas / matplotlib / Jupyter magics) at the end |
| [`4-unsupervised-learning.ipynb`](4-unsupervised-learning.ipynb) | K-means · GMM · agglomerative clustering · linear / isotonic / polynomial / logistic regression |
| [`5-supervised-learning.ipynb`](5-supervised-learning.ipynb)     | KNN · decision trees & random forests · naive Bayes · SVM & SVR · train/test discipline |
| [`6-neural-networks.ipynb`](6-neural-networks.ipynb)             | perceptron & XOR · feed-forward + back-propagation from scratch · `MLPClassifier` / `MLPRegressor` · activations · MNIST weight visualization |
| [`7-nlp.ipynb`](7-nlp.ipynb)                                     | corpora & frequency analysis · concordance / similar / dispersion · bag-of-words classification · POS tagging · chunking & IOB · tweet sentiment (and its label leakage) — **plus a "beyond the basics" appendix**: TF-IDF, n-grams, stemming vs lemmatization, BPE, embeddings, LDA, NER, evaluation, transformers/LLMs, Hebrew NLP |
| [`7-nlp-talk.ipynb`](7-nlp-talk.ipynb)                           | a compact companion for a talk: the bag-of-words pipeline end to end, plus one-slide demonstrations (tokenization, stop words and negation, what a bag of words discards, why one split is not enough, choosing the vocabulary size) |
| [`public_data.py`](public_data.py)                               | one loader per dataset; downloads from the original publisher on first use and caches under `data/` |

Structure inside each part:

1. **Main ideas & strategy** — what the part is about.
2. **Problems it solves & how** — the motivation.
3. **Tools / algorithms** — for each: _input → output → how it works_, then the runnable version.
4. **Near-real-world examples** — end-to-end scenarios on real data.

Anything tied to one specific algorithm is documented in that algorithm's own section; only what is useful _everywhere_ goes in the cheatsheet.

## Data

Every dataset is public and fetched from its source by [`public_data.py`](public_data.py) — nothing is redistributed in this repository.

| Dataset | Publisher |
| --- | --- |
| Iris; Wisconsin Diagnostic Breast Cancer | [UCI Machine Learning Repository](https://archive.ics.uci.edu/) |
| US death rates and life expectancy since 1900 | US National Center for Health Statistics, via [data.cdc.gov](https://data.cdc.gov/) |
| US heart-disease mortality by county | CDC Interactive Atlas of Heart Disease and Stroke, via [data.cdc.gov](https://data.cdc.gov/) |
| NYC air quality; NYC population by neighbourhood; NYC posted speed limits | [NYC Open Data](https://opendata.cityofnewyork.us/) |
| Ames house prices (De Cock, 2011); MNIST | [OpenML](https://www.openml.org/) |
| Handwritten digits (8×8) | bundled with scikit-learn |
| Gutenberg, Brown, film reviews, CoNLL-2000, tweets | [NLTK data](https://www.nltk.org/nltk_data/) |

Public datasets get updated, so a re-run can move a number slightly from what the stored outputs show.

# Environment

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt          # Windows: .venv\Scripts\pip

# NLTK corpora for part 7 (~250 MB, one-off)
.venv/bin/python -c "import nltk; [nltk.download(p) for p in \
    ['punkt','punkt_tab','stopwords','wordnet','omw-1.4','gutenberg','brown', \
     'movie_reviews','conll2000','twitter_samples','averaged_perceptron_tagger_eng', \
     'tagsets_json','maxent_ne_chunker_tab','words']]"

.venv/bin/jupyter lab
```

Run the notebooks from this folder, so `import public_data` resolves. Python 3.12 is what `requirements.txt` is pinned against.

Environment notes worth keeping:

- **`setuptools` is required, not optional** — `memory_profiler` imports `distutils`, which Python 3.12 removed, and setuptools supplies the shim. Without it `%load_ext memory_profiler` fails.
- **Verify notebooks with the plain inline backend**, not `MPLBACKEND=Agg`. Jupyter closes figures at the end of each cell; Agg does not, so a 3-D axes from an earlier cell stays current and later cells fail with errors that don't exist in real use.
- Rendering trees with `export_graphviz` needs the system `graphviz` binary; `sklearn.tree.plot_tree` (used here) needs nothing.
