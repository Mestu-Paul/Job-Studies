# AI, ML & Big Data — Notes

## What recent exams ask

- AI vs ML vs DL (which contains which).
- Supervised vs unsupervised vs reinforcement learning; classify an algorithm or a task (classification, regression, clustering).
- Overfitting vs underfitting from given train/test accuracies; bias–variance.
- Train / validation / test split, cross-validation; parameters vs hyperparameters (whose hyperparameter is "number of neighbours"?).
- Metrics from a confusion matrix: accuracy, precision, recall, F1; which metric for which situation.
- Ensembles (bagging / random forest vs boosting / AdaBoost / XGBoost); baseline classifier Zero-R.
- Neural networks: neuron output calculation, activation functions (ReLU hidden, sigmoid/softmax output), CNN for images, RNN/LSTM for sequences.
- Transformers and attention as the basis of LLMs; tokens, prompts, hallucination, RAG, fine-tuning, generative AI, explainable AI.
- Model Context Protocol (MCP): clients, servers, and what servers expose (tools, resources, prompts).
- Agent types (simple reflex → learning agent).
- NLP basics (tokenization, stemming, stop words); cosine similarity on small vectors.
- Fuzzy logic; big data 5 Vs; Hadoop ecosystem (HDFS, MapReduce, YARN, Hive, Pig, HBase); Spark.
- Data preprocessing (missing values, normalization, encoding); metadata.

---

## 1. AI, ML, DL

| Term | Meaning |
|---|---|
| AI | machines doing tasks needing human-like intelligence (reasoning, planning, perception) |
| ML | subset of AI: learns patterns from data instead of explicit rules |
| DL | subset of ML: multi-layer (deep) neural networks; learns features automatically |
| Generative AI | creates new content (text, images, code, audio) — LLMs, diffusion models, GANs |

**DL ⊂ ML ⊂ AI.** Turing test (Alan Turing, 1950). "Artificial intelligence" term: John McCarthy, Dartmouth 1956.

### Learning paradigms

| Type | Data | Tasks | Algorithms |
|---|---|---|---|
| **Supervised** | **labelled** (input + correct output) | classification (discrete label), regression (continuous value) | linear regression, logistic regression, decision tree, random forest, SVM, KNN, naive Bayes, neural nets |
| **Unsupervised** | unlabelled | clustering, dimensionality reduction, association | K-means, hierarchical clustering, DBSCAN, PCA, Apriori |
| Semi-supervised | few labels + many unlabelled | | |
| **Reinforcement** | rewards / penalties from an environment | sequential decisions (games, robots) | Q-learning, policy gradients |
| Self-supervised | labels made from the data itself (next word) | LLM pre-training | |

Traps:
- **Logistic regression = classification**, despite the name.
- Spam / not spam, fraud / not fraud = classification. House price, loan amount = regression. Customer segments without labels = clustering.

### Algorithm one-liners

| Algorithm | Remember |
|---|---|
| Linear regression | fits a line; minimises squared error |
| Logistic regression | sigmoid → probability → class |
| Decision tree | splits by **information gain (entropy)** (ID3) or **Gini index** (CART); interpretable |
| KNN | lazy learner; majority vote of k nearest points; hyperparameter **k**; needs feature scaling |
| Naive Bayes | Bayes' theorem + "naive" assumption: features **conditionally independent** given the class |
| SVM | finds the **maximum-margin hyperplane**; kernel trick for non-linear data |
| K-means | k centroids; assign to nearest, recompute means; must choose k |
| Hierarchical clustering | agglomerative (bottom-up) / divisive (top-down); **dendrogram** |
| PCA | dimensionality reduction to directions of maximum variance |
| Apriori | association rules (support, confidence) |

---

## 2. Fitting, bias–variance, validation

| | Underfitting | Good fit | Overfitting |
|---|---|---|---|
| Train accuracy | low | high | very high |
| Test accuracy | low | high (close to train) | much lower than train |
| Bias / variance | **high bias** | balanced | **high variance** |
| Example | train 56%, test 48% | train 92%, test 90% | train 99%, test 70% |
| Fix | more features, more complex model, train longer, less regularization | — | more data, regularization (L1/L2), dropout, early stopping, pruning, simpler model, cross-validation |

- **Bias** = error from wrong assumptions (too simple). **Variance** = sensitivity to the particular training set (too complex). Total error ≈ bias² + variance + irreducible noise.

| Split | Used for |
|---|---|
| Training set | learn parameters (weights) |
| Validation set | tune **hyperparameters**, choose model, early stopping |
| Test set | final unbiased performance estimate; touched once |

- Common splits: 70/30, 80/20, or 60/20/20.
- **k-fold cross-validation:** split into k folds; train on k−1, validate on 1; repeat k times; average. 5-fold on 1,000 samples → each model trains on 800, validates on 200. Leave-one-out = k equals n.
- **Data leakage:** test information sneaking into training → over-optimistic scores.

| Parameters | Hyperparameters |
|---|---|
| learned **from data** during training | set **before** training by the user / tuning |
| weights, biases, regression coefficients, split thresholds | learning rate, epochs, batch size, number of layers, **k in KNN**, number of trees, max depth, C in SVM, k in K-means |

Trap: "number of neighbours" is a KNN hyperparameter; ordinary linear regression has no such setting.

---

## 3. Evaluation metrics

Confusion matrix (positive = the class of interest):

| | Predicted + | Predicted − |
|---|---|---|
| **Actual +** | TP | FN (type II error) |
| **Actual −** | FP (type I error) | TN |

| Metric | Formula | Use when |
|---|---|---|
| Accuracy | (TP + TN) / total | classes balanced |
| **Precision** | TP / (TP + FP) | false positives costly (spam filter deleting real mail) |
| **Recall** (sensitivity, TPR) | TP / (TP + FN) | false negatives costly (disease, fraud missed) |
| Specificity (TNR) | TN / (TN + FP) | |
| **F1** | 2PR / (P + R) | imbalanced data; balance of P and R |
| FPR | FP / (FP + TN) | ROC curve = TPR vs FPR; AUC = area |

Worked example: TP 40, FP 10, FN 20, TN 30 → accuracy 70/100 = 0.70; precision 40/50 = 0.80; recall 40/60 ≈ 0.67; F1 = 2(0.8)(0.667)/(1.467) ≈ 0.73.

- **Accuracy paradox:** 950 normal, 50 fraud → "always normal" scores 95% accuracy but 0 recall.
- Regression metrics: MAE, MSE, RMSE, R².
- **Zero-R:** baseline that always predicts the **majority class**, ignoring all features. **One-R:** one rule set from the single best attribute.

---

## 4. Ensembles

| | Bagging | Boosting |
|---|---|---|
| Training | models in **parallel** on bootstrap samples | models **sequentially**; each focuses on previous errors (re-weights) |
| Combine | voting / averaging | weighted vote / sum |
| Mainly reduces | **variance** | **bias** |
| Examples | **Random forest** (bagging + random feature subsets of decision trees) | **AdaBoost**, Gradient Boosting, **XGBoost**, LightGBM, CatBoost |

Stacking: a meta-model learns how to combine base models.

---

## 5. Data preprocessing

| Step | Methods |
|---|---|
| Missing values | drop rows/columns; **impute** with mean / median / mode; model-based |
| Outliers | z-score, IQR rule |
| **Min-max normalization** | x′ = (x − min) / (max − min) → [0, 1] |
| **Standardization (z-score)** | z = (x − mean) / std → mean 0, std 1 |
| Encoding | **label encoding** (category → integer); **one-hot** (category → binary columns) |
| Feature selection / extraction | filter, wrapper; PCA |
| Imbalance | oversampling (SMOTE), undersampling, class weights |

Example: min 20, max 70, x = 45 → (45 − 20)/50 = 0.5.
Scaling matters for distance/gradient methods (KNN, K-means, SVM, neural nets); trees don't need it.
**Metadata** = data about data (column names, types, source, timestamps).

---

## 6. Neural networks and deep learning

- **Neuron:** output = f(Σ wᵢxᵢ + b). Weights and bias are learned; f is the activation.
- Perceptron (Rosenblatt) = single neuron with step function; can only separate **linearly separable** data (cannot learn XOR). Multi-layer perceptron (MLP) can.
- Training: forward pass → loss → **backpropagation** (chain rule) → **gradient descent** update w ← w − η·∂L/∂w. η = learning rate. Epoch = one pass over all training data; batch = samples per update.
- Loss: MSE for regression; cross-entropy for classification.

| Activation | Range | Where |
|---|---|---|
| Step | {0, 1} | original perceptron |
| **Sigmoid** | (0, 1) | **binary** classification output |
| tanh | (−1, 1) | zero-centred hidden units, RNNs |
| **ReLU** max(0, x) | [0, ∞) | **default for hidden layers**; cheap, eases vanishing gradient |
| Leaky ReLU | small slope for x < 0 | fixes "dying ReLU" |
| **Softmax** | probabilities summing to 1 | **multi-class** output |
| Linear | ℝ | regression output |

Worked example: x = (1, 2), w = (0.5, −1), b = 1 → z = 0.5 − 2 + 1 = −0.5 → ReLU(z) = 0, sigmoid(z) ≈ 0.38.

| Architecture | Best for | Key idea |
|---|---|---|
| **CNN** | **images**, video, spatial data | convolution filters (shared weights) + pooling + fully connected layers |
| **RNN** | sequences (text, speech, time series) | hidden state carries memory; suffers vanishing gradient |
| **LSTM** / GRU | long sequences | **gates** (input, forget, output) fix vanishing gradient |
| **Transformer** | language, now vision too | **self-attention**, parallel processing of whole sequence |
| Autoencoder | compression, anomaly detection | encoder → bottleneck → decoder |
| GAN | image generation | generator vs discriminator |

- Vanishing gradient: gradients shrink through many layers/time steps (sigmoid/tanh). Fixes: ReLU, LSTM/GRU, residual connections, batch norm.
- Dropout: randomly switch off neurons during training → less overfitting.

---

## 7. Transformers and LLMs

- **Transformer:** "Attention Is All You Need" (Vaswani et al., Google, 2017). No recurrence; **self-attention** lets each token weigh every other token. Uses positional encoding and multi-head attention.
- Attention(Q, K, V) = softmax(QKᵀ / √dₖ) V.
- Encoder-only: **BERT** (understanding). Decoder-only: **GPT** family (generation). Encoder-decoder: T5, original translation model.
- **LLM** = very large transformer pre-trained (self-supervised) on huge text to predict the next token.

| Term | Meaning |
|---|---|
| **Token** | unit of text the model processes — a word or sub-word piece (BPE); limits and pricing are counted in tokens |
| Context window | max tokens the model can attend to at once (prompt + output) |
| **Prompt** | input instructions/context; zero-shot (no examples), few-shot (a few examples), chain-of-thought |
| Temperature | randomness of sampling; low = more deterministic |
| Embedding | vector representing meaning; similar meaning → high cosine similarity |
| **Hallucination** | fluent but false or made-up output stated confidently |
| **RAG** | Retrieval-Augmented Generation: retrieve relevant documents (often from a **vector database**) and add them to the prompt → grounded, up-to-date answers **without retraining** |
| **Fine-tuning** | further training a pre-trained model on task/domain data; **updates weights** (LoRA = cheap adapter-based fine-tuning) |
| RLHF | reinforcement learning from human feedback; aligns chat models |
| Multimodal | handles text + images/audio |

RAG vs fine-tuning: RAG adds **knowledge** at query time; fine-tuning changes **behaviour/style** by retraining weights.

- **Explainable AI (XAI):** making model decisions understandable to humans (LIME, SHAP, feature importance). Needed in banking for credit decisions, audit and regulation.

### Model Context Protocol (MCP)
- Open standard (introduced by Anthropic, 2024) for connecting AI applications to external tools and data — "a USB-C port for AI".
- **Host / client:** the AI application (chat app, IDE, agent) that connects to servers.
- **Server:** exposes capabilities to clients:

| Server primitive | Meaning | Controlled by |
|---|---|---|
| **Tools** | functions the model can call (query DB, send request) | model |
| **Resources** | data/context to read (files, records) | application |
| **Prompts** | reusable prompt templates / workflows | user |

- Messages use JSON-RPC 2.0; transports: stdio (local) and HTTP (remote).

---

## 8. AI agents (Russell & Norvig)

| Agent | Decides using |
|---|---|
| **Simple reflex** | current percept only, condition–action rules (thermostat) |
| **Model-based reflex** | internal model/state of the world for partially observable environments |
| **Goal-based** | which action reaches a **goal** (search, planning) |
| **Utility-based** | which action maximises **utility** (how good / preferred a state is) |
| **Learning** | improves with experience: performance element, learning element, critic, problem generator |

PEAS = Performance measure, Environment, Actuators, Sensors.
Environment properties: fully/partially observable, deterministic/stochastic, episodic/sequential, static/dynamic, discrete/continuous, single/multi-agent.
LLM agents: LLM + tools + memory + planning loop (often connected to tools through MCP).

---

## 9. NLP basics

| Step | Example |
|---|---|
| **Tokenization** | "Bank opens at 10" → [Bank, opens, at, 10] |
| Lower-casing / normalisation | "Bank" → "bank" |
| **Stop-word removal** | drop "the", "is", "at", "and" |
| **Stemming** | crude suffix chopping: "connecting", "connected" → "connect" (Porter stemmer); may give non-words ("studies" → "studi") |
| **Lemmatization** | dictionary base form: "better" → "good", "was" → "be" |
| POS tagging | noun, verb, adjective labels |
| NER | named entities: person, organisation, place, amount |
| Bag of words / **TF-IDF** | word counts / weight rare-but-present words higher |
| Word embeddings | Word2Vec, GloVe; dense meaning vectors |
| Sentiment analysis | positive / negative / neutral |

### Cosine similarity
cos θ = (A · B) / (‖A‖ ‖B‖). Range −1 to 1 (0 to 1 for non-negative vectors). Measures **direction**, not length.
- A = (1, 2, 2), B = (2, 1, 2): A·B = 2 + 2 + 4 = 8; ‖A‖ = ‖B‖ = 3 → 8/9 ≈ 0.89.
- (2, 4) and (1, 2) → 1 (same direction). (1, 0) and (0, 1) → 0 (orthogonal).

---

## 10. Fuzzy logic

- Lotfi Zadeh (1965). **Many-valued** logic: truth / membership degree anywhere in **[0, 1]**, not just 0 or 1 (crisp/Boolean).
- Fuzzy AND = **min**, OR = **max**, NOT = **1 − μ**.
- Fuzzy system: **fuzzification → rule evaluation (inference) → defuzzification** (centroid method common).
- Uses: washing machines, AC control, credit risk scoring.

---

## 11. Big data

| V | Meaning |
|---|---|
| **Volume** | huge size (TB–PB) |
| **Velocity** | speed of generation/processing (streams, real-time) |
| **Variety** | structured, semi-structured (JSON, XML), unstructured (text, images, video) |
| **Veracity** | trustworthiness / quality / accuracy |
| **Value** | business usefulness |

(Older textbooks: 3 Vs = Volume, Velocity, Variety.)

### Hadoop ecosystem

| Component | Role |
|---|---|
| **HDFS** | distributed file system; files split into **blocks (128 MB default, Hadoop 2+; 64 MB in Hadoop 1)**, **replication factor 3** |
| NameNode / DataNode | master holds metadata (namespace, block locations) / workers store blocks |
| **MapReduce** | batch processing: **map** → **shuffle & sort** (group by key) → **reduce** |
| **YARN** | resource management and job scheduling (ResourceManager, NodeManager) — Hadoop 2 |
| **Hive** | data warehouse on Hadoop; SQL-like **HiveQL** |
| **Pig** | data-flow scripting language **Pig Latin** |
| **HBase** | column-oriented NoSQL database on HDFS (modelled on Google Bigtable); real-time random read/write |
| Sqoop | bulk transfer between RDBMS and Hadoop |
| Flume | collect/ingest log data |
| ZooKeeper | coordination service |
| Oozie | workflow scheduler |
| Mahout | ML library on Hadoop |

Block calc: 500 MB file, 128 MB blocks → ⌈500/128⌉ = 4 blocks (3 × 128 + 116); with replication 3 → 12 block replicas, about 1,500 MB raw storage.

### Spark
- **In-memory** cluster computing; keeps intermediate results in RAM instead of writing to disk between stages → much faster than MapReduce for iterative jobs (ML, graph).
- Core abstraction **RDD** (Resilient Distributed Dataset); DataFrames.
- Modules: Spark SQL, Spark Streaming / Structured Streaming, **MLlib**, GraphX.
- Runs on YARN, Kubernetes or standalone; can read HDFS.
- Kafka = distributed streaming / messaging platform often feeding Spark.

| | MapReduce | Spark |
|---|---|---|
| Intermediate data | disk | memory |
| Style | batch only | batch + streaming + ML + graph |
| Speed | slower | faster (especially iterative) |
