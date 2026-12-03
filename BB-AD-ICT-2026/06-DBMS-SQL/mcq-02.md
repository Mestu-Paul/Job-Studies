# DBMS & SQL — MCQ Set 02: Transactions, concurrency, recovery, indexing & OLAP

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** In ACID, the letter "A" stands for:
- a) Availability
- b) Atomicity
- c) Authentication
- d) Accuracy

**2.** During a fund transfer, Tk 5,000 is debited from account A, and the server crashes before account B is credited. On restart the debit is undone. Which ACID property is being protected?
- a) Consistency
- b) Isolation
- c) Durability
- d) Atomicity

**3.** A transaction commits, and a moment later the data centre loses power. On restart the committed changes are still present. Which property does this show?
- a) Durability
- b) Atomicity
- c) Isolation
- d) Consistency

**4.** Which DBMS component is mainly responsible for the isolation property?
- a) Recovery manager
- b) Query optimizer
- c) Concurrency-control manager
- d) DDL compiler

**5.** Which TCL command marks a point inside a transaction so that a later rollback can undo only the work done after that point?
- a) SAVEPOINT
- b) COMMIT
- c) GRANT
- d) TRUNCATE

**6.** T1 updates a balance from 1000 to 500. T2 reads 500. T1 then rolls back. The problem T2 faced is a:
- a) lost update
- b) dirty read
- c) phantom read
- d) non-repeatable read

**7.** T1 reads an employee's salary twice. Between the two reads, T2 updates that salary and commits, so T1 sees two different values. This is a:
- a) dirty read
- b) lost update
- c) phantom read
- d) non-repeatable read

**8.** T1 runs `SELECT COUNT(*) FROM Account WHERE branch = 'Dhaka'` twice. Between the two runs, T2 inserts a new Dhaka account and commits, so the count changes. This is a:
- a) dirty read
- b) lost update
- c) phantom read
- d) deadlock

**9.** According to the SQL standard, the lowest isolation level that prevents dirty reads is:
- a) READ COMMITTED
- b) READ UNCOMMITTED
- c) REPEATABLE READ
- d) SERIALIZABLE

**10.** According to the SQL standard, which isolation level is the only one that prevents phantom reads?
- a) READ UNCOMMITTED
- b) READ COMMITTED
- c) REPEATABLE READ
- d) SERIALIZABLE

**11.** The two phases of the two-phase locking protocol are:
- a) read phase and write phase
- b) growing phase and shrinking phase
- c) lock phase and commit phase
- d) validation phase and write phase

**12.** Basic two-phase locking guarantees:
- a) freedom from deadlock
- b) freedom from cascading rollback
- c) conflict serializability
- d) freedom from starvation

**13.** Under strict two-phase locking, a transaction holds its exclusive (write) locks until:
- a) its lock point
- b) the end of its growing phase
- c) its first read operation
- d) it commits or aborts

**14.** Which pair of locks can two different transactions hold on the same data item at the same time?
- a) Shared and shared
- b) Shared and exclusive
- c) Exclusive and exclusive
- d) Exclusive and shared

**15.** "Data about data" — such as table names, column types and owners stored in the system catalog — is called:
- a) a data mart
- b) a fact table
- c) metadata
- d) a materialized view

**16.** Consider the schedule
```
R1(A), W2(A), R2(B), W1(B)
```
Which statement is correct?
- a) It is conflict serializable, equivalent to T1 → T2
- b) It is not conflict serializable, because the precedence graph has a cycle
- c) It is conflict serializable, equivalent to T2 → T1
- d) It is a serial schedule

**17.** Consider the schedule
```
R1(A), W1(A), R2(A), W2(A), R1(B), W1(B)
```
Is it conflict serializable?
- a) Yes, equivalent to T1 followed by T2
- b) Yes, equivalent to T2 followed by T1
- c) No, the precedence graph has a cycle
- d) It cannot be determined from the schedule

**18.** A bank's teller and ATM system that records thousands of short deposits and withdrawals per minute is an example of:
- a) OLAP
- b) data mining
- c) a data mart
- d) OLTP

**19.** A DBMS detects deadlock by finding a cycle in the:
- a) precedence graph
- b) B+ tree
- c) wait-for graph
- d) ER diagram

**20.** Under the wait-die scheme, T1 (timestamp 5, older) requests a lock held by T2 (timestamp 10, younger). What happens?
- a) T1 is rolled back
- b) T1 waits
- c) T2 is rolled back
- d) Both are rolled back

**21.** Under the wound-wait scheme, T1 (timestamp 5, older) requests a lock held by T2 (timestamp 10, younger). What happens?
- a) T2 is rolled back (wounded)
- b) T1 waits
- c) T1 is rolled back
- d) Nothing; both continue

**22.** The write-ahead logging (WAL) rule says:
- a) a data page must be written to disk before its log record
- b) log records are written only at checkpoints
- c) a log record must reach stable storage before the data page it describes
- d) no log is needed for committed transactions

**23.** The main purpose of a checkpoint in log-based recovery is to:
- a) lock all data items
- b) prevent deadlock
- c) encrypt the log file
- d) reduce the amount of log that must be scanned during recovery

**24.** After a crash, the log contains `<T1 start>`, `<T1 commit>`, `<T2 start>` and no commit record for T2. With immediate-update recovery, the recovery manager will:
- a) undo T1 and redo T2
- b) redo T1 and undo T2
- c) redo both T1 and T2
- d) undo both T1 and T2

**25.** The main purpose of creating an index on a column is to:
- a) reduce the storage used by the table
- b) speed up INSERT operations
- c) speed up searching and retrieval on that column
- d) put the table into 3NF

**26.** How many clustered indexes can a table have?
- a) At most one
- b) Exactly two
- c) Any number
- d) One per column

**27.** Which statement about a B+ tree index is correct?
- a) Data pointers are stored only in internal nodes
- b) Leaf nodes are never linked to each other
- c) It supports only equality search, not range search
- d) All data pointers are at the leaf level and the leaves are linked, which suits range queries

**28.** A stored procedure is:
- a) a virtual table defined by a query
- b) a precompiled, named set of SQL statements stored in the database and invoked explicitly
- c) code that runs automatically whenever a row is inserted
- d) a type of index

**29.** A trigger is:
- a) called explicitly with EXEC
- b) run only when the database starts
- c) executed automatically in response to INSERT, UPDATE or DELETE on a table
- d) a kind of clustered index

**30.** A manager views monthly sales and then asks to see the yearly totals instead. Which OLAP operation is this?
- a) Drill-down
- b) Slice
- c) Pivot
- d) Roll-up

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Atomicity, Consistency, Isolation, Durability. |
| 2 | d | All-or-nothing: a half-done transfer must be undone → atomicity. |
| 3 | a | Committed changes surviving a crash = durability. |
| 4 | c | Locking / timestamp protocols of the concurrency-control manager give isolation. Recovery manager handles atomicity and durability. |
| 5 | a | SAVEPOINT name; later ROLLBACK TO name undoes only work after it. |
| 6 | b | T2 read a value that was never committed → dirty read. |
| 7 | d | Same row read twice gives different values because of another committed update → non-repeatable read. |
| 8 | c | New rows appearing in a range query = phantom. |
| 9 | a | READ COMMITTED prevents dirty reads; READ UNCOMMITTED allows them. |
| 10 | d | REPEATABLE READ still allows phantoms in the standard; only SERIALIZABLE stops all three. |
| 11 | b | Growing: acquire locks only. Shrinking: release locks only. |
| 12 | c | 2PL ensures conflict serializability but can still deadlock and can cause cascading rollback. |
| 13 | d | Strict 2PL keeps X locks until commit/abort, which avoids cascading rollback. |
| 14 | a | Only S–S is compatible; any combination with X conflicts. |
| 15 | c | Metadata = data about data, kept in the data dictionary. |
| 16 | b | R1(A) before W2(A) → edge T1 → T2. R2(B) before W1(B) → edge T2 → T1. Cycle → not conflict serializable. |
| 17 | a | Only conflicts are on A, all T1-before-T2 (W1(A) → R2(A), W1(A) → W2(A), R1(A) → W2(A)). B is used by T1 alone. Graph T1 → T2, acyclic. |
| 18 | d | Many short, current-data transactions = OLTP. OLAP is analytical over historical data. |
| 19 | c | Wait-for graph cycle = deadlock. Precedence graph is for serializability testing. |
| 20 | b | Wait-die: an older requester waits; a younger requester dies. |
| 21 | a | Wound-wait: an older requester wounds (rolls back) the younger holder; a younger requester waits. |
| 22 | c | WAL: log first, then data, so undo/redo information always exists. |
| 23 | d | Recovery only needs the log from the last checkpoint onward. |
| 24 | b | Committed T1 is redone; uncommitted T2 is undone. |
| 25 | c | An index speeds reads; it costs extra space and slows writes. |
| 26 | a | The clustered index fixes the physical row order, so only one is possible. |
| 27 | d | B+ tree: data pointers in leaves, leaves chained → efficient range scans. Hash index suits equality only. |
| 28 | b | Stored procedures are precompiled and called with CALL / EXEC. (a) is a view, (c) is a trigger. |
| 29 | c | Triggers fire automatically (BEFORE/AFTER) on DML events. |
| 30 | d | Month → year is aggregating to a coarser level = roll-up. Drill-down is the reverse. |

</details>
