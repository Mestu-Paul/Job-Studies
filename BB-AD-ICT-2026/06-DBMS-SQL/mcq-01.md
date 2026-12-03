# DBMS & SQL — MCQ Set 01: Data models, keys, ER & normalization

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** The relational data model was proposed by:
- a) Peter Chen
- b) Charles Bachman
- c) E. F. Codd
- d) Raymond Boyce

**2.** Which of the following is a graph database?
- a) Redis
- b) Neo4j
- c) Cassandra
- d) MongoDB

**3.** Which of the following is NOT a relational DBMS?
- a) PostgreSQL
- b) Microsoft SQL Server
- c) Oracle Database
- d) Apache Cassandra

**4.** Redis is best described as:
- a) an in-memory key-value store
- b) a graph database
- c) a relational DBMS
- d) a document store using BSON

**5.** In the three-schema architecture, the level that describes how data is actually stored on disk (files, indexes) is the:
- a) external level
- b) internal level
- c) conceptual level
- d) view level

**6.** A new attribute is added to a table in the conceptual schema, and existing user views and application programs keep working without change. This is:
- a) physical data independence
- b) data abstraction
- c) logical data independence
- d) data encapsulation

**7.** The DBA creates a new index and moves a table to a faster disk. The conceptual schema does not change. This illustrates:
- a) physical data independence
- b) logical data independence
- c) referential integrity
- d) normalization

**8.** The number of attributes (columns) in a relation is called its:
- a) cardinality
- b) domain
- c) tuple count
- d) degree

**9.** A minimal super key is called a:
- a) foreign key
- b) candidate key
- c) composite key
- d) alternate key

**10.** Candidate keys that are not chosen as the primary key are called:
- a) foreign keys
- b) super keys
- c) alternate keys
- d) surrogate keys

**11.** A foreign key constraint is used to enforce:
- a) referential integrity
- b) entity integrity
- c) domain integrity
- d) physical data independence

**12.** In an ER diagram, a weak entity set is drawn as a:
- a) rectangle
- b) diamond
- c) double ellipse
- d) double rectangle

**13.** Which statement best describes a weak entity set?
- a) It has no attributes at all
- b) It does not participate in any relationship
- c) It cannot be uniquely identified by its own attributes and depends on an owner entity
- d) It always contains a multivalued attribute

**14.** Student and Course have a many-to-many relationship "Enrolls". When the ER diagram is converted to tables, Enrolls becomes:
- a) a separate table whose primary key combines the primary keys of Student and Course
- b) a foreign key column in Student only
- c) a foreign key column in Course only
- d) nothing, because M:N relationships cannot be stored in a relational database

**15.** A relation is in 1NF when:
- a) it has no transitive dependency
- b) every attribute holds only atomic values (no repeating groups)
- c) every determinant is a candidate key
- d) it has no partial dependency

**16.** Moving a relation from 1NF to 2NF removes:
- a) transitive dependency
- b) multivalued dependency
- c) join dependency
- d) partial dependency

**17.** Moving a relation from 2NF to 3NF removes:
- a) transitive dependency of non-prime attributes on a key
- b) partial dependency only
- c) multivalued dependency
- d) every possible kind of redundancy

**18.** A relation is in BCNF if, for every non-trivial functional dependency X → Y:
- a) Y is a prime attribute
- b) X is a prime attribute
- c) X is a super key
- d) Y is a super key

**19.** Which is a main advantage of a DBMS over a traditional file-processing system?
- a) No backups are ever needed
- b) All data must be kept in a single file
- c) It is always faster for a tiny single-user program
- d) Reduced redundancy and inconsistency, with controlled concurrent access

**20.** R(A, B, C, D) has the FDs A → B, B → C, C → D. The candidate key of R is:
- a) B
- b) A
- c) AB
- d) AD

**21.** For the same relation R(A, B, C, D) with A → B, B → C, C → D, the highest normal form R satisfies is:
- a) 2NF
- b) 3NF
- c) BCNF
- d) 1NF but not 2NF

**22.** R(A, B, C, D, E) has the FDs A → B, BC → D, D → E. What is the closure (AC)⁺?
- a) {A, B, C}
- b) {A, B, C, D}
- c) {A, B, C, D, E}
- d) {A, C, D}

**23.** Consider `Result(StudentID, CourseID, StudentName, Grade)` with primary key (StudentID, CourseID) and FDs (StudentID, CourseID) → Grade and StudentID → StudentName. The highest normal form of Result is:
- a) 2NF
- b) 1NF
- c) 3NF
- d) BCNF

**24.** R(A, B, C, D) with FDs AB → C and C → D is decomposed into R1(A, B, C) and R2(C, D). The primary keys of R1 and R2 are:
- a) AB and D
- b) A and C
- c) ABC and CD
- d) AB and C

**25.** Relation R(A, B, C, D) has exactly one candidate key, A. How many super keys does R have?
- a) 4
- b) 8
- c) 15
- d) 16

**26.** R(A, B, C) has the FDs A → B, B → C, C → A. How many candidate keys does R have?
- a) 1
- b) 2
- c) 3
- d) 4

**27.** A decomposition of R into R1 and R2 is guaranteed to be lossless-join when:
- a) R1 ∩ R2 → R1 or R1 ∩ R2 → R2 holds
- b) R1 ∩ R2 is empty
- c) R1 and R2 have the same number of attributes
- d) R1 and R2 are both in 1NF

**28.** Which is NOT one of Inmon's characteristics of a data warehouse?
- a) Subject-oriented
- b) Integrated
- c) Time-variant
- d) Volatile

**29.** In a star schema, the central table that holds the numeric measures (e.g. sales amount) is the:
- a) dimension table
- b) lookup table
- c) fact table
- d) staging table

**30.** In a bank's transaction data, 200 baskets were analysed: 40 contain "savings account" and 10 contain both "savings account" and "debit card". What is the confidence of the rule savings account → debit card?
- a) 25%
- b) 5%
- c) 20%
- d) 50%

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | c | E. F. Codd, 1970. Peter Chen proposed the ER model; Bachman the network model. |
| 2 | b | Neo4j stores nodes and edges. Redis is key-value, Cassandra wide-column, MongoDB document. |
| 3 | d | Cassandra is a NoSQL wide-column store; CQL only looks like SQL. |
| 4 | a | Redis keeps key → value pairs in memory; widely used as a cache. BSON documents are MongoDB. |
| 5 | b | Internal (physical) level describes storage structures. |
| 6 | c | Changing the conceptual schema without affecting external views/programs = logical data independence. |
| 7 | a | Changing the internal level without changing the conceptual schema = physical data independence (easier of the two). |
| 8 | d | Degree = number of attributes; cardinality = number of tuples. |
| 9 | b | A candidate key is a super key with no redundant attribute. |
| 10 | c | Unchosen candidate keys are alternate keys. |
| 11 | a | FK values must match an existing referenced key (or be NULL). Entity integrity is about the PK not being NULL. |
| 12 | d | Double rectangle = weak entity; double diamond = identifying relationship; double ellipse = multivalued attribute. |
| 13 | c | Weak entity key = owner's PK + its own partial key (discriminator). |
| 14 | a | M:N always needs its own table; PK = (StudentID, CourseID). |
| 15 | b | 1NF = atomic values, no repeating groups. |
| 16 | d | 2NF removes partial dependency (non-prime attribute depending on part of a composite key). |
| 17 | a | 3NF removes transitive dependency (key → non-key → non-key). |
| 18 | c | BCNF: every determinant must be a super key. |
| 19 | d | DBMS centralises control: less redundancy, consistency, concurrency control, security, recovery. |
| 20 | b | A⁺ = A → B → C → D = ABCD. A never appears on a right side, so it must be in every key. |
| 21 | a | Key is a single attribute, so no partial dependency → 2NF. B → C is transitive (B not a super key, C non-prime) → not 3NF. |
| 22 | c | AC → add B (A → B) → add D (BC → D) → add E (D → E) = ABCDE, so AC is a key. |
| 23 | b | StudentName depends on StudentID, which is only part of the key → partial dependency → not 2NF. |
| 24 | d | R1 keeps AB → C, so key AB. R2 keeps C → D, so key C. |
| 25 | b | Any set containing A is a super key: A plus any subset of {B, C, D} = 2³ = 8. |
| 26 | c | A⁺ = B⁺ = C⁺ = ABC, so A, B and C are each candidate keys → 3. |
| 27 | a | The common attributes must functionally determine one whole fragment (be its super key). |
| 28 | d | A warehouse is non-volatile: data is loaded and read, not updated in place. |
| 29 | c | Fact table in the centre holds measures + FKs to dimension tables. |
| 30 | a | Confidence = both / antecedent = 10 / 40 = 25%. Trap: 10 / 200 = 5% is the support. |

</details>
