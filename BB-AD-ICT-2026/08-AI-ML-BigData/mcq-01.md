# AI, ML & Big Data — MCQ Set 01: ML fundamentals, evaluation & data preprocessing

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which correctly shows the relationship between AI, machine learning (ML) and deep learning (DL)?
- a) ML ⊂ DL ⊂ AI
- b) AI ⊂ ML ⊂ DL
- c) DL ⊂ AI ⊂ ML
- d) DL ⊂ ML ⊂ AI

**2.** Supervised learning requires:
- a) labelled training data
- b) no data at all
- c) only reward signals from an environment
- d) unlabelled data only

**3.** Predicting the market value of a flat (in taka) from its size and location is a:
- a) classification task
- b) clustering task
- c) regression task
- d) association-rule task

**4.** Which of the following is an unsupervised learning algorithm?
- a) Logistic regression
- b) K-means clustering
- c) Support vector machine
- d) Naive Bayes

**5.** An agent learns to play a game by trial and error, receiving points for good moves and penalties for bad ones. This is:
- a) reinforcement learning
- b) supervised learning
- c) unsupervised learning
- d) semi-supervised learning

**6.** Principal Component Analysis (PCA) is mainly used for:
- a) classification
- b) increasing the number of features
- c) labelling data
- d) dimensionality reduction

**7.** Despite its name, logistic regression is mainly used for:
- a) predicting continuous values
- b) classification
- c) clustering
- d) dimensionality reduction

**8.** A model scores 56% accuracy on the training set and 48% on the test set. The most likely diagnosis is:
- a) overfitting (high variance)
- b) a good fit
- c) underfitting (high bias)
- d) data leakage

**9.** A model scores 99% on the training set but only 70% on the test set. This indicates:
- a) overfitting (high variance)
- b) underfitting
- c) high bias
- d) an ideal model

**10.** Which of these helps reduce overfitting?
- a) Adding many more layers and parameters
- b) Training for more epochs without any stopping rule
- c) Regularization (L1/L2), dropout or more training data
- d) Evaluating on the training set instead of a test set

**11.** Which of the following is a hyperparameter of KNN that ordinary linear regression does not have?
- a) Slope coefficient
- b) Weights learned by gradient descent
- c) Intercept
- d) Number of neighbours, k

**12.** In machine learning, model parameters are:
- a) values set by hand before training starts
- b) values learned from the data during training, such as weights
- c) the number of trees in a forest
- d) the learning rate

**13.** You run 5-fold cross-validation on a dataset of 1,000 samples. On how many samples is each of the five models trained?
- a) 200
- b) 1,000
- c) 800
- d) 500

**14.** The main purpose of a validation set is to:
- a) tune hyperparameters and choose between models
- b) give the final unbiased estimate of performance
- c) learn the model weights
- d) store the class labels

**Questions 15–17 use this confusion matrix (positive class = fraud):**

| | Predicted fraud | Predicted normal |
|---|---|---|
| Actual fraud | 40 | 20 |
| Actual normal | 10 | 30 |

**15.** What is the precision?
- a) 0.67
- b) 0.80
- c) 0.70
- d) 0.57

**16.** What is the recall?
- a) 0.80
- b) 0.70
- c) 0.57
- d) 0.67

**17.** What is the F1 score (to two decimals)?
- a) 0.73
- b) 0.80
- c) 0.67
- d) 0.70

**18.** In disease screening, failing to detect a sick patient is very costly. Which metric should be maximised?
- a) Precision
- b) Accuracy
- c) Recall (sensitivity)
- d) Specificity

**19.** A dataset has 950 legitimate and 50 fraudulent transactions. A model that predicts "legitimate" for every transaction achieves an accuracy of:
- a) 50%
- b) 95%
- c) 5%
- d) 100%

**20.** The Zero-R baseline classifier:
- a) uses all attributes to build rules
- b) builds one rule from the single best attribute
- c) builds a full decision tree
- d) always predicts the majority class, ignoring all attributes

**21.** Random forest is an example of:
- a) boosting
- b) stacking
- c) bagging of decision trees
- d) clustering

**22.** Which pair are both boosting algorithms?
- a) AdaBoost and XGBoost
- b) Random forest and bagging
- c) K-means and DBSCAN
- d) PCA and LDA

**23.** The ID3 decision-tree algorithm chooses the attribute to split on using:
- a) Euclidean distance
- b) information gain (entropy)
- c) cosine similarity
- d) the learning rate

**24.** A model with high variance:
- a) is too simple for the data
- b) underfits the data
- c) shows the same error on training and test data
- d) is very sensitive to the training data and tends to overfit

**25.** A KNN classifier (k = 3) has these one-dimensional training points: x = 1 (A), 2 (A), 4 (B), 5 (B), 6 (B). Using Euclidean distance, how is the query point x = 3.4 classified?
- a) A
- b) It cannot be classified
- c) B
- d) Both A and B

**26.** Replacing missing values in the "age" column with the mean age is called:
- a) imputation
- b) normalization
- c) one-hot encoding
- d) tokenization

**27.** Using min-max normalization, a feature has minimum 20 and maximum 70. What is the normalized value of 45?
- a) 0.25
- b) 0.50
- c) 0.64
- d) 0.90

**28.** One-hot encoding is used to:
- a) scale numeric values into [0, 1]
- b) fill in missing values
- c) remove outliers
- d) convert a categorical variable into binary (0/1) columns

**29.** The "naive" assumption in a naive Bayes classifier is that:
- a) features are conditionally independent given the class
- b) all classes always have equal probability
- c) the data is linearly separable
- d) every feature follows a uniform distribution

**30.** A support vector machine (SVM) classifies data by:
- a) grouping unlabelled points into clusters
- b) voting among the nearest neighbours
- c) finding the hyperplane with the maximum margin between classes
- d) building a sequence of if-then splits

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | d | Deep learning is a subset of ML, which is a subset of AI. |
| 2 | a | Supervised = each example has a known correct label. |
| 3 | c | Output is a continuous number → regression. |
| 4 | b | K-means groups unlabelled data. The others need labels. |
| 5 | a | Rewards and penalties from an environment = reinforcement learning. |
| 6 | d | PCA projects data onto fewer directions of maximum variance. |
| 7 | b | Sigmoid gives a probability, thresholded into a class. Classic trap. |
| 8 | c | Both scores low and close → model too simple → underfitting / high bias. |
| 9 | a | Large gap between train and test → memorised training data → overfitting / high variance. |
| 10 | c | Regularization, dropout, early stopping and more data all fight overfitting; (a) and (b) make it worse. |
| 11 | d | k is set before training for KNN. Slope, intercept and weights are learned parameters. |
| 12 | b | Parameters are learned; hyperparameters (trees, learning rate) are set beforehand. |
| 13 | c | Each fold = 1000 / 5 = 200; training uses the other 4 folds = 800. |
| 14 | a | Validation guides tuning; the test set is kept for the final estimate. |
| 15 | b | TP = 40, FP = 10 → 40 / 50 = 0.80. |
| 16 | d | TP = 40, FN = 20 → 40 / 60 ≈ 0.67. |
| 17 | a | F1 = 2 × 0.8 × 0.667 / (0.8 + 0.667) = 1.067 / 1.467 ≈ 0.73. (Accuracy would be 70 / 100 = 0.70.) |
| 18 | c | Recall = TP / (TP + FN); maximising it minimises missed positives. |
| 19 | b | 950 / 1000 = 95%, yet recall for fraud is 0 — accuracy misleads on imbalanced data. |
| 20 | d | Zero-R predicts the most frequent class; One-R is the single-best-attribute rule (option b). |
| 21 | c | Random forest = bootstrap samples (bagging) + random feature subsets of trees. |
| 22 | a | AdaBoost and XGBoost train learners sequentially on previous errors. |
| 23 | b | ID3 uses entropy-based information gain; CART uses the Gini index. |
| 24 | d | High variance = fits noise in the training set → overfits. (a), (b) describe high bias. |
| 25 | c | Distances: 4 → 0.6 (B), 2 → 1.4 (A), 5 → 1.6 (B), 1 → 2.4, 6 → 2.6. Three nearest: B, A, B → majority B. |
| 26 | a | Filling missing values with a statistic = imputation. |
| 27 | b | (45 − 20) / (70 − 20) = 25 / 50 = 0.50. |
| 28 | d | Each category becomes its own 0/1 column. |
| 29 | a | Features are assumed independent of each other once the class is known. |
| 30 | c | SVM maximises the margin; kernels handle non-linear data. |

</details>
