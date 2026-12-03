# AI, ML & Big Data — MCQ Set 02: Neural networks, LLMs, agents, NLP & big data

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which activation function is most commonly used in the hidden layers of modern deep neural networks?
- a) Step function
- b) ReLU
- c) Linear
- d) Softmax

**2.** A network must classify a handwritten digit into one of 10 classes. Which activation is most suitable for its output layer?
- a) ReLU
- b) tanh
- c) Softmax
- d) Linear

**3.** What are ReLU(−3) and ReLU(2)?
- a) 0 and 2
- b) −3 and 2
- c) 0 and 0
- d) 3 and 2

**4.** A neuron has inputs x = (1, 2), weights w = (0.5, −1), bias b = 1 and a ReLU activation. What is its output?
- a) −0.5
- b) 1.5
- c) 0.5
- d) 0

**5.** Convolutional neural networks (CNNs) are best suited for:
- a) storing relational tables
- b) clustering unlabelled tabular data
- c) image recognition and other spatial data
- d) generating reward signals

**6.** LSTM networks were introduced mainly to overcome which problem of plain RNNs?
- a) Overfitting in CNNs
- b) Vanishing gradients over long sequences
- c) The need for labelled data
- d) Slow GPU memory

**7.** The architecture underlying GPT and most modern large language models is the:
- a) Transformer
- b) Convolutional neural network
- c) Restricted Boltzmann machine
- d) Self-organizing map

**8.** The core mechanism that lets a Transformer relate every token to every other token in a sequence is:
- a) convolution
- b) recurrence
- c) max pooling
- d) self-attention

**9.** In the context of large language models, a "token" is:
- a) a password used to log in to the model
- b) a full document
- c) a unit of text, such as a word or part of a word, that the model processes
- d) a single GPU core

**10.** A chatbot confidently cites a banking regulation that does not exist. This behaviour is called:
- a) hallucination
- b) overfitting
- c) tokenization
- d) attention

**11.** Retrieval-Augmented Generation (RAG) works by:
- a) retraining all model weights on new documents
- b) retrieving relevant documents from an external source and adding them to the prompt before generating an answer
- c) compressing the model so it runs on a phone
- d) replacing the language model with a search engine

**12.** Fine-tuning a large language model means:
- a) only rewriting the prompt more carefully
- b) retrieving documents at query time
- c) reducing the number of tokens in the prompt
- d) further training a pre-trained model on task- or domain-specific data, updating its weights

**13.** In the Model Context Protocol (MCP), the AI application (for example a chat assistant or IDE) is the host. The component inside it that holds the connection to one MCP server is the:
- a) client (inside a host)
- b) server
- c) resource
- d) prompt

**14.** Which three primitives does an MCP server expose to AI clients?
- a) Tokens, embeddings and weights
- b) Models, datasets and GPUs
- c) Tools, resources and prompts
- d) Agents, users and channels

**15.** An agent selects actions using only the current percept and a set of condition–action rules, with no memory of the past. It is a:
- a) model-based reflex agent
- b) simple reflex agent
- c) goal-based agent
- d) utility-based agent

**16.** A route-planning agent knows several routes reach the destination and picks the one that is fastest and cheapest overall. It is best described as a:
- a) simple reflex agent
- b) model-based reflex agent
- c) goal-based agent
- d) utility-based agent

**17.** What is the cosine similarity between A = (1, 2, 2) and B = (2, 1, 2)?
- a) 0.67
- b) 1.00
- c) 0.89
- d) 0.44

**18.** What is the cosine similarity between the vectors (2, 4) and (1, 2)?
- a) 1
- b) 0
- c) 0.5
- d) 2

**19.** Removing common words such as "the", "is" and "and" before text analysis is called:
- a) stemming
- b) lemmatization
- c) tokenization
- d) stop-word removal

**20.** Reducing "connected", "connecting" and "connection" to "connect" by chopping off suffixes is called:
- a) tokenization
- b) stemming
- c) part-of-speech tagging
- d) named entity recognition

**21.** Fuzzy logic differs from Boolean logic because:
- a) truth values can be any degree between 0 and 1
- b) truth values can only be 0 or 1
- c) it works only with crisp sets
- d) it cannot be used in control systems

**22.** Which list gives the commonly cited 5 Vs of big data?
- a) Volume, Velocity, Virtualization, Validation, Value
- b) Volume, Visibility, Variety, Vendor, Value
- c) Volume, Velocity, Variety, Veracity, Value
- d) Velocity, Version, Variety, Volatility, Virtue

**23.** In big data, "veracity" refers to:
- a) the speed at which data arrives
- b) the trustworthiness, quality and accuracy of the data
- c) the total size of the data
- d) the number of different data formats

**24.** A 500 MB file is stored in HDFS with a block size of 128 MB and a replication factor of 3. How many block replicas are stored in the cluster?
- a) 4
- b) 3
- c) 15
- d) 12

**25.** In Hadoop 2 and later, YARN is responsible for:
- a) cluster resource management and job scheduling
- b) storing file blocks on disk
- c) running SQL-like queries
- d) acting as a column-oriented database

**26.** Which Hadoop ecosystem tool provides a SQL-like query language for data stored in HDFS?
- a) Pig
- b) HBase
- c) Hive
- d) ZooKeeper

**27.** The main reason Apache Spark is faster than Hadoop MapReduce for iterative jobs is that Spark:
- a) does not need a cluster
- b) is written in COBOL
- c) never reads data from distributed storage
- d) keeps intermediate data in memory instead of writing it to disk between steps

**28.** In a MapReduce word-count job, which phase groups all the values belonging to the same key before the reducers run?
- a) Map
- b) Shuffle and sort
- c) Input split
- d) Output write

**29.** The goal of explainable AI (XAI) is to:
- a) make models run faster
- b) make models larger
- c) make a model's decisions understandable to humans
- d) remove the need for training data

**30.** Which is an example of generative AI?
- a) A model that writes a new customer-service reply or creates an image from a text prompt
- b) A spam filter that labels emails as spam or not spam
- c) K-means grouping customers into segments
- d) A regression model predicting loan default probability

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | ReLU = max(0, x): cheap and eases vanishing gradients; default for hidden layers. |
| 2 | c | Softmax turns the 10 outputs into probabilities that sum to 1. Sigmoid suits binary output. |
| 3 | a | ReLU outputs 0 for negative input and the input itself otherwise. |
| 4 | d | z = 0.5 × 1 + (−1) × 2 + 1 = −0.5; ReLU(−0.5) = 0. Trap: −0.5 is z before activation. |
| 5 | c | Convolution filters detect local spatial patterns (edges, shapes). |
| 6 | b | LSTM gates (input, forget, output) keep gradients from vanishing over long sequences. |
| 7 | a | GPT = Generative Pre-trained Transformer. |
| 8 | d | Self-attention weighs every token against every other ("Attention Is All You Need", 2017). |
| 9 | c | Text is split into tokens (words or sub-word pieces); context limits are counted in tokens. |
| 10 | a | Fluent but false output stated as fact = hallucination. RAG and grounding reduce it. |
| 11 | b | RAG adds retrieved context to the prompt; model weights are not changed. |
| 12 | d | Fine-tuning changes the weights; (a) is prompt engineering and (b) is RAG. |
| 13 | a | The host creates one MCP client per server; each client keeps a 1:1 connection to its server. |
| 14 | c | Servers expose tools (callable functions), resources (data) and prompts (templates). |
| 15 | b | Current percept + condition–action rules only = simple reflex. |
| 16 | d | Reaching the goal is not enough; it ranks goal states by preference → utility-based. |
| 17 | c | A·B = 2 + 2 + 4 = 8; ‖A‖ = √9 = 3, ‖B‖ = 3 → 8 / 9 ≈ 0.89. |
| 18 | a | (2, 4) = 2 × (1, 2): same direction → cos θ = 1. Cosine ignores length. |
| 19 | d | Stop words carry little meaning and are filtered out. |
| 20 | b | Stemming chops suffixes by rule (Porter); lemmatization uses a dictionary base form. |
| 21 | a | Fuzzy logic is many-valued: membership degree anywhere in [0, 1]. |
| 22 | c | Volume, Velocity, Variety, Veracity, Value. |
| 23 | b | Veracity = how accurate and reliable the data is. Velocity is speed, Volume is size, Variety is formats. |
| 24 | d | ⌈500 / 128⌉ = 4 blocks (3 × 128 + 116); 4 × 3 replicas = 12. |
| 25 | a | YARN = Yet Another Resource Negotiator (ResourceManager + NodeManagers). HDFS stores blocks. |
| 26 | c | Hive offers HiveQL. Pig uses the Pig Latin data-flow language; HBase is a NoSQL column store. |
| 27 | d | Spark caches RDDs/DataFrames in memory; MapReduce writes to disk between map and reduce stages. |
| 28 | b | Shuffle and sort brings all (word, 1) pairs for a word to the same reducer. |
| 29 | c | XAI explains why a model decided something (LIME, SHAP); important for credit decisions and audit. |
| 30 | a | Generative AI creates new content; (b), (c), (d) classify, cluster or predict. |

</details>
