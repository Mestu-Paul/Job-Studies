# DBMS & SQL — Notes

## What recent exams ask

- DBMS vs file system: why a DBMS (redundancy, inconsistency, concurrency, security, integrity, recovery).
- Name-the-type: which product is relational vs NoSQL, and which NoSQL family (document / column / key-value / graph).
- Three-schema architecture; logical vs physical data independence.
- Keys: super, candidate, primary, alternate, foreign, composite; "find the key(s)" from FDs, including after a decomposition.
- ER model symbols, weak entity, cardinality, mapping M:N to tables.
- Normalization: which NF removes what (2NF partial, 3NF transitive), BCNF condition, "highest NF of this relation", FD closure.
- ACID scenarios (debit without credit → atomicity; survives crash → durability), transaction states, COMMIT / ROLLBACK / SAVEPOINT.
- Concurrency anomalies (dirty read, lost update, non-repeatable read, phantom) and isolation levels.
- Two-phase locking (growing / shrinking), conflict serializability via precedence graph, deadlock handling, log-based recovery.
- Indexing (why, B+ tree, clustered vs non-clustered), views, triggers, stored procedures.
- SQL command categories (DDL / DML / DCL / TCL), DELETE vs TRUNCATE vs DROP.
- Query reading: logical execution order, WHERE vs HAVING, aggregates with NULL, DISTINCT, LIKE, join row counts, subqueries, UNION vs UNION ALL, constraints, nth-highest salary.
- Data warehouse vs OLTP, OLAP operations, data mining, metadata.

---

## 1. Basics

| Term | Meaning |
|---|---|
| Relation / tuple / attribute | table / row / column |
| Degree | number of **attributes** (columns) |
| Cardinality | number of **tuples** (rows) |
| Domain | set of allowed values of an attribute |
| Schema vs instance | structure (rarely changes) vs data at a moment |
| Metadata | data about data; stored in the **data dictionary / system catalog** |
| DBA | defines schema, storage, access rights, backup/recovery |

**DBMS over file system:** less redundancy and inconsistency, easy data access (query language), data isolation solved, integrity constraints enforced centrally, atomic updates, concurrent access control, security, backup and recovery.

**Relational model:** E. F. Codd (1970). **ER model:** Peter Chen (1976). Older models: hierarchical (IBM IMS, tree), network (CODASYL, graph).

### Relational vs NoSQL products

| Type | Examples | Data shape | Typical use |
|---|---|---|---|
| Relational (RDBMS) | MySQL, Oracle, PostgreSQL, SQL Server, IBM Db2, SQLite, MariaDB | tables, SQL, fixed schema | banking, OLTP |
| Document | MongoDB, CouchDB | JSON/BSON documents | catalogues, content |
| Wide-column (column-family) | Cassandra, HBase | rows with dynamic column families | huge write volumes, time series |
| Key-value | Redis (in-memory), DynamoDB, Riak | key → value | cache, sessions |
| Graph | Neo4j | nodes + edges | social networks, fraud rings |

- NoSQL: schema-flexible, horizontally scalable, often BASE (Basically Available, Soft state, Eventually consistent) instead of strict ACID.
- Trap: **Cassandra is not relational**, even though its query language CQL looks like SQL.

### Three-schema (ANSI/SPARC) architecture

| Level | Also called | Describes |
|---|---|---|
| External | view level | what each user/app sees |
| Conceptual | logical level | all entities, attributes, relationships, constraints |
| Internal | physical level | files, indexes, storage structures |

| Data independence | Change at | Without changing | Difficulty |
|---|---|---|---|
| **Physical** | internal (add index, change file organisation, move disk) | conceptual schema | easier |
| **Logical** | conceptual (add/remove attribute or table) | external schemas / app programs | **harder** |

---

## 2. Keys and integrity

| Key | Definition |
|---|---|
| Super key | any set of attributes that uniquely identifies a tuple |
| Candidate key | **minimal** super key (no proper subset is a super key) |
| Primary key | the chosen candidate key; NOT NULL + UNIQUE |
| Alternate key | candidate keys not chosen as primary |
| Composite key | key with 2+ attributes |
| Foreign key | attribute(s) referring to the primary/candidate key of another (or same) table |
| Surrogate key | system-generated (e.g. auto-increment ID) with no business meaning |

- **Entity integrity:** primary key cannot be NULL.
- **Referential integrity:** foreign key value must match an existing referenced key or be NULL (ON DELETE CASCADE / SET NULL / RESTRICT).
- **Prime attribute:** part of some candidate key. **Non-prime:** not part of any.
- Super key count: n attributes, single candidate key of 1 attribute → **2^(n−1)** super keys.
- Shortcut to find keys: attributes that never appear on any FD's right side **must** be in every key. Start from them and take the closure.

---

## 3. ER model

| Symbol | Meaning |
|---|---|
| Rectangle | strong entity set |
| **Double rectangle** | weak entity set |
| Ellipse | attribute |
| Underlined attribute | key attribute |
| Dashed underline | partial key (discriminator) of a weak entity |
| **Double ellipse** | multivalued attribute (e.g. phone numbers) |
| Dashed ellipse | derived attribute (Age from DateOfBirth) |
| Diamond | relationship |
| Double diamond | identifying relationship (weak entity ↔ owner) |
| Double line | total participation |

- **Weak entity:** cannot be identified by its own attributes; key = owner's PK + partial key. Always total participation in the identifying relationship. Example: Dependent of Employee, Installment of Loan.
- Composite attribute: Name → First, Middle, Last.
- Cardinality: 1:1, 1:N, N:1, M:N.

| ER → tables | Rule |
|---|---|
| Strong entity | own table |
| Weak entity | table with owner's PK + partial key as PK |
| 1:N | put FK on the **N side** |
| 1:1 | FK on either side (prefer total-participation side) |
| **M:N** | **separate table**; PK = both entities' PKs |
| Multivalued attribute | separate table (entity PK + value) |

Minimum tables: two entities with M:N relationship → **3** tables; with 1:N → **2** tables.

---

## 4. Relational algebra (quick)

| Op | Symbol | Does |
|---|---|---|
| Selection | σ | picks **rows** |
| Projection | π | picks **columns** (removes duplicates) |
| Union / Difference | ∪ / − | union-compatible relations |
| Cartesian product | × | m × n rows |
| Rename | ρ | renames |
| Join | ⋈ | σ over × |
| Division | ÷ | "for all" queries |

Fundamental set: σ, π, ∪, −, ×, ρ. Join, intersection, division are derived.

---

## 5. Functional dependencies and normalization

**Armstrong's axioms:** reflexivity (Y ⊆ X ⇒ X → Y), augmentation (X → Y ⇒ XZ → YZ), transitivity (X → Y, Y → Z ⇒ X → Z). Derived: union, decomposition, pseudo-transitivity. Sound and complete.

**Closure X⁺:** start with X, keep adding RHS of any FD whose LHS is already inside. If X⁺ = all attributes, X is a super key.

Worked example: R(A,B,C,D,E), A→B, BC→D, D→E. (AC)⁺ = AC → +B → +D → +E = ABCDE. A and C never appear on a RHS, so AC is the only candidate key.

| NF | Condition | Removes |
|---|---|---|
| 1NF | all values atomic, no repeating groups | multivalued / repeating columns |
| 2NF | 1NF + no non-prime attribute depends on **part** of a candidate key | **partial dependency** |
| 3NF | 2NF + for every X → A: X is super key **or** A is prime | **transitive dependency** |
| BCNF | for every non-trivial X → Y, **X is a super key** | every non-key determinant |
| 4NF | BCNF + no non-trivial multivalued dependency | MVD |
| 5NF | no non-trivial join dependency | JD |

Remember:
- Single-attribute candidate keys only → relation is automatically in **2NF** (no "part" of a key exists).
- Every BCNF relation is in 3NF; not vice versa.
- Every relation with **two attributes** is in BCNF.
- 3NF decomposition can always be **lossless + dependency-preserving**. BCNF is always lossless but **may lose dependencies**.
- **Lossless join** of R into R1, R2: (R1 ∩ R2) → R1 or (R1 ∩ R2) → R2, i.e. common attributes are a super key of one side.
- Normalization reduces redundancy and update/insert/delete anomalies; denormalization is used in data warehouses for read speed.

Typical exam pattern: R(A,B,C,D), A→B, B→C, C→D → key A, in 2NF (single-attribute key), **not 3NF** (B→C transitive).

Finding keys after decomposition: project the FDs onto each fragment. R(A,B,C,D), AB→C, C→D split into R1(A,B,C) key **AB**, R2(C,D) key **C**.

---

## 6. Transactions and ACID

| Property | Meaning | Ensured by | Exam scenario |
|---|---|---|---|
| **Atomicity** | all or nothing | recovery manager (undo log) | money debited, crash before credit → debit undone |
| **Consistency** | DB moves from one valid state to another | integrity constraints + application logic | total of two accounts unchanged after transfer |
| **Isolation** | concurrent txns don't see each other's partial work | concurrency-control manager (locks) | two tellers updating same account |
| **Durability** | committed changes survive failure | recovery manager (redo log, stable storage) | power cut after COMMIT, data still there |

Transaction states: **active → partially committed → committed**; or active/partially committed → **failed → aborted**.

| TCL | Effect |
|---|---|
| COMMIT | make changes permanent |
| ROLLBACK | undo all changes since start / last commit |
| SAVEPOINT s | named point inside a transaction |
| ROLLBACK TO s | undo only work after s; transaction still open |

---

## 7. Concurrency control

| Anomaly | What happens |
|---|---|
| **Dirty read** | T2 reads a value written by T1 which later **rolls back** |
| **Lost update** | T1 and T2 both read X, both write; one write overwrites the other |
| **Non-repeatable read** | T1 reads same row twice, T2 **updated** it in between |
| **Phantom read** | T1 re-runs a range query, T2 **inserted/deleted** matching rows in between |

| Isolation level (SQL standard) | Dirty | Non-repeatable | Phantom |
|---|---|---|---|
| READ UNCOMMITTED | possible | possible | possible |
| READ COMMITTED | prevented | possible | possible |
| REPEATABLE READ | prevented | prevented | possible |
| SERIALIZABLE | prevented | prevented | prevented |

### Schedules
- **Conflicting operations:** different transactions, same data item, at least one is a **write** (R-W, W-R, W-W).
- **Conflict serializable** ⇔ **precedence graph is acyclic**. Edge Ti → Tj if Ti's op comes first in a conflicting pair. A topological order gives the equivalent serial schedule.
- Every conflict-serializable schedule is view-serializable, not vice versa (blind writes).
- Recoverable: Tj commits only after Ti if Tj read Ti's write. Cascadeless: read only committed data. Strict: no read/write of uncommitted writes.

### Locking

| Held \ Requested | S (shared/read) | X (exclusive/write) |
|---|---|---|
| S | compatible | no |
| X | no | no |

- **Two-phase locking (2PL):** **growing phase** (acquire only) then **shrinking phase** (release only). Lock point = end of growing. Guarantees **conflict serializability**; does **not** prevent deadlock or cascading rollback.
- **Strict 2PL:** X locks held until commit/abort → cascadeless. **Rigorous 2PL:** all locks until commit.
- Timestamp ordering: older timestamp gets priority; Thomas' write rule ignores obsolete writes.

### Deadlock in DBMS
- Detection: **wait-for graph** has a cycle → abort a victim.
- Prevention by timestamp (older = smaller timestamp):

| Scheme | Older requests item held by younger | Younger requests item held by older |
|---|---|---|
| **Wait-die** (non-preemptive) | older **waits** | younger **dies** (rolled back) |
| **Wound-wait** (preemptive) | older **wounds** younger (younger rolled back) | younger **waits** |

- Timeout-based schemes also used.

---

## 8. Recovery

- **Log-based:** records `<T start>`, `<T, X, old, new>`, `<T commit>`.
- **Write-ahead logging (WAL):** log record goes to stable storage **before** the data page it describes.
- After crash: **redo** transactions with both start and commit; **undo** those with start but no commit (immediate update). Deferred update needs redo only (no undo).
- **Checkpoint:** limits how much log must be scanned on restart.
- Shadow paging: copy-on-write pages, no log needed. ARIES: analysis → redo → undo.
- Failure types: transaction failure, system crash, disk (media) failure → backup + log.

---

## 9. Indexing, views, triggers, procedures

| Item | Remember |
|---|---|
| Index | speeds up **reads/search**; slows INSERT/UPDATE/DELETE; uses extra space |
| Clustered index | determines physical row order; **at most one per table** |
| Non-clustered | separate structure with pointers; many per table |
| Dense vs sparse | entry for every key vs for some (one per block) |
| **B+ tree** | balanced; all data pointers in **leaves**; leaves **linked** → good for range queries; default in most RDBMS |
| B tree | data pointers in internal nodes too |
| Hash index | equality search only, poor for ranges |
| View | **virtual table** from a stored query; security + simplicity; no data stored |
| Materialized view | stores the result physically; refreshed |
| Trigger | runs **automatically** on INSERT / UPDATE / DELETE (BEFORE / AFTER) |
| Stored procedure | precompiled, named SQL block called explicitly (`CALL` / `EXEC`); may take parameters |
| Function | returns a value, usable inside SELECT |
| Cursor | row-by-row processing of a result set |

---

## 10. SQL command categories

| Category | Commands |
|---|---|
| DDL | CREATE, ALTER, DROP, **TRUNCATE**, RENAME |
| DML | SELECT\*, INSERT, UPDATE, DELETE, MERGE |
| DCL | GRANT, REVOKE |
| TCL | COMMIT, ROLLBACK, SAVEPOINT |

\* Some books put SELECT in a separate DQL group; if DQL is not an option, SELECT is DML.

| | DELETE | TRUNCATE | DROP |
|---|---|---|---|
| Type | DML | DDL | DDL |
| WHERE allowed | yes | no | no |
| Removes | chosen rows | all rows | rows **and** structure |
| Table remains | yes | yes | no |
| Row triggers fire | yes | no | no |
| Speed | slowest (row-by-row log) | fast | fast |
| Rollback | yes | Oracle: no (auto-commit); SQL Server/PostgreSQL: yes inside a transaction | Oracle: no |

---

## 11. Query reading

**Logical order:** `FROM → (JOIN/ON) → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT/TOP`

- Because SELECT runs after WHERE, a column alias cannot be used in WHERE (but can in ORDER BY).
- **WHERE** filters rows **before** grouping, cannot contain aggregates. **HAVING** filters **groups** after GROUP BY, can use aggregates.
- Every non-aggregated column in SELECT must appear in GROUP BY.

### Aggregates and NULL
| Expression | NULL behaviour |
|---|---|
| COUNT(\*) | counts all rows |
| COUNT(col) | ignores NULL |
| SUM / AVG / MIN / MAX | ignore NULL; AVG = sum of non-null / count of non-null |
| `col = NULL` | UNKNOWN → no rows; use `IS NULL` / `IS NOT NULL` |
| `NULL + 5` | NULL |
| `COALESCE(col, 0)` | first non-null value |

Values 10, 20, NULL, 30 → COUNT(\*)=4, COUNT(x)=3, SUM=60, AVG=20 (not 15).

### Patterns and predicates
| Pattern | Matches |
|---|---|
| `LIKE 'A%'` | starts with A |
| `LIKE '%A'` | ends with A |
| `LIKE '%A%'` | contains A |
| `LIKE '_A%'` | second character A |
| `LIKE 'A_%'` | starts with A, at least 2 chars |
| `LIKE '____'` | exactly 4 chars |
| `BETWEEN 10 AND 20` | **inclusive** both ends |
| `IN (…)` | any listed value |
| `> ALL (subq)` | greater than the maximum |
| `> ANY (subq)` | greater than the minimum |

`ORDER BY col DESC` = descending; default is ASC. `DISTINCT` removes duplicate rows from the result.

### Joins (A has m rows, B has n rows)
| Join | Result |
|---|---|
| CROSS JOIN | exactly **m × n** rows |
| INNER JOIN | only matching pairs (0 … m×n) |
| LEFT JOIN | all A rows + matches; unmatched A rows get NULLs |
| RIGHT JOIN | all B rows + matches |
| FULL OUTER JOIN | matches + unmatched of both sides |
| Self join | table joined to itself with aliases (employee–manager) |
| Natural join | equi-join on all same-named columns, one copy kept |

Find rows with no match: `A LEFT JOIN B ON … WHERE B.key IS NULL`.

### Set operators
| Operator | Duplicates |
|---|---|
| UNION | removed |
| UNION ALL | kept (faster) |
| INTERSECT | common rows |
| EXCEPT / MINUS (Oracle) | in first, not in second |

Columns must match in number and compatible types.

### Constraints
| Constraint | Purpose |
|---|---|
| NOT NULL | value required |
| UNIQUE | no duplicates (NULLs usually allowed) |
| PRIMARY KEY | UNIQUE + NOT NULL; one per table |
| FOREIGN KEY | referential integrity |
| CHECK | condition, e.g. `CHECK (age >= 18)` |
| DEFAULT | value when none given |

### Nth-highest salary
```sql
-- 2nd highest
SELECT MAX(salary) FROM Employee
WHERE salary < (SELECT MAX(salary) FROM Employee);

-- Nth highest (MySQL/PostgreSQL), N = 3
SELECT DISTINCT salary FROM Employee
WHERE salary IS NOT NULL
ORDER BY salary DESC
LIMIT 1 OFFSET 2;          -- OFFSET = N - 1

-- Nth highest, correlated
SELECT DISTINCT salary FROM Employee e1
WHERE 3 - 1 = (SELECT COUNT(DISTINCT salary) FROM Employee e2
               WHERE e2.salary > e1.salary);
```
Traps: forgetting DISTINCT when salaries repeat; OFFSET is N−1; PostgreSQL sorts NULL **first** in DESC.

### Writing queries
```sql
CREATE TABLE Account (id INT PRIMARY KEY, balance DECIMAL(12,2) CHECK (balance >= 0));
ALTER TABLE Employee ADD email VARCHAR(100);
UPDATE Employee SET salary = salary * 1.10 WHERE dept = 'IT';
DELETE FROM Employee WHERE emp_id = 7;
INSERT INTO Employee (emp_id, name) VALUES (7, 'Rina');
GRANT SELECT ON Employee TO clerk;
REVOKE SELECT ON Employee FROM clerk;
CREATE VIEW HighPaid AS SELECT name, salary FROM Employee WHERE salary > 55000;
CREATE INDEX idx_emp_dept ON Employee(dept);
```

---

## 12. Data warehouse, OLAP, data mining

| | OLTP | OLAP / data warehouse |
|---|---|---|
| Purpose | day-to-day transactions (ATM, teller, core banking) | analysis, reporting, decisions |
| Data | current, detailed | historical, summarised |
| Operations | many short INSERT/UPDATE | few complex read queries |
| Design | normalised (3NF) | denormalised (star / snowflake) |
| Users | clerks, customers | managers, analysts |

- **Data warehouse (Inmon):** subject-oriented, integrated, **time-variant**, **non-volatile**. Trap: "volatile" is wrong.
- Data mart = departmental subset of a warehouse. Loaded via **ETL** (Extract, Transform, Load).
- **Star schema:** central **fact table** (measures, FKs) + denormalised dimension tables. **Snowflake:** dimensions normalised further. **Galaxy:** several fact tables.

| OLAP op | Does |
|---|---|
| Roll-up | aggregate to coarser level (month → year) |
| Drill-down | finer level (year → month) |
| Slice | fix one dimension (year = 2025) |
| Dice | sub-cube by conditions on 2+ dimensions |
| Pivot | rotate axes |

- MOLAP (multidimensional storage), ROLAP (relational), HOLAP (hybrid).
- **Data mining / KDD:** discovering patterns in large data. Tasks: classification, clustering, association rules, regression, anomaly detection.
- Association rule X → Y: **support** = transactions with X and Y / total; **confidence** = transactions with X and Y / transactions with X. Apriori algorithm; market-basket analysis.
- **Metadata** = data about data (table names, column types, owners, load times).
