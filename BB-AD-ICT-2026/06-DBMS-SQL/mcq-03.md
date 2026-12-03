# DBMS & SQL — MCQ Set 03: SQL query reading & writing

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which of the following is a DDL command?
- a) TRUNCATE
- b) UPDATE
- c) INSERT
- d) COMMIT

**2.** GRANT and REVOKE belong to which category of SQL commands?
- a) DDL
- b) DML
- c) DCL
- d) TCL

**3.** Which command removes all rows from a table while keeping the table structure, is classed as DDL, and cannot take a WHERE clause?
- a) DELETE
- b) TRUNCATE
- c) DROP
- d) ALTER

**4.** Which command removes both the data and the definition (structure) of a table?
- a) DELETE
- b) TRUNCATE
- c) ALTER
- d) DROP

**5.** What is the logical order in which a DBMS processes the clauses of a SELECT statement?
- a) SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY
- b) FROM → WHERE → SELECT → GROUP BY → HAVING → ORDER BY
- c) FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY
- d) FROM → GROUP BY → WHERE → HAVING → SELECT → ORDER BY

**6.** Why does the following query fail?
```sql
SELECT dept, AVG(salary)
FROM Employee
WHERE AVG(salary) > 40000
GROUP BY dept;
```
- a) Aggregate functions cannot be used in WHERE; the condition belongs in HAVING
- b) AVG cannot be used together with GROUP BY
- c) dept must not appear in the SELECT list
- d) GROUP BY must be written before FROM

**7.** `WHERE name LIKE 'A_%'` returns names that:
- a) end with A
- b) contain A anywhere
- c) are exactly two characters long and start with A
- d) start with A and are at least two characters long

**8.** Which pattern finds names whose second letter is "a"?
- a) `LIKE 'a%'`
- b) `LIKE '_a%'`
- c) `LIKE '%a_'`
- d) `LIKE '%a'`

**9.** What does this query return?
```sql
SELECT * FROM Employee WHERE commission = NULL;
```
- a) All rows whose commission is NULL
- b) A syntax error in every DBMS
- c) No rows, because a comparison with NULL is UNKNOWN; IS NULL is needed
- d) All rows of the table

**10.** Table T has one column x with the values 10, 20, NULL, 30. What does `SELECT COUNT(*), COUNT(x), AVG(x) FROM T;` return?
- a) 4, 3, 20
- b) 4, 4, 15
- c) 3, 3, 20
- d) 4, 3, 15

**11.** The dept column of a table holds IT, IT, HR, HR, Finance, IT. How many rows does `SELECT DISTINCT dept FROM Employee;` return?
- a) 6
- b) 3
- c) 2
- d) 1

**Questions 12–19 use this Employee table:**

| emp_id | name | dept | salary | manager_id |
|---|---|---|---|---|
| 1 | Rahim | IT | 70000 | NULL |
| 2 | Karim | IT | 50000 | 1 |
| 3 | Salma | HR | 45000 | 1 |
| 4 | Nadia | HR | NULL | 3 |
| 5 | Tanvir | Finance | 50000 | 1 |
| 6 | Mitu | IT | 60000 | 2 |

**12.** How many rows does this query return?
```sql
SELECT dept, COUNT(*)
FROM Employee
GROUP BY dept
HAVING COUNT(*) > 1;
```
- a) 1
- b) 3
- c) 6
- d) 2

**13.** What does this query return?
```sql
SELECT MAX(salary) FROM Employee
WHERE salary < (SELECT MAX(salary) FROM Employee);
```
- a) 60000
- b) 70000
- c) 50000
- d) NULL

**14.** What does this query (MySQL/PostgreSQL) return?
```sql
SELECT DISTINCT salary FROM Employee
WHERE salary IS NOT NULL
ORDER BY salary DESC
LIMIT 1 OFFSET 2;
```
- a) 70000
- b) 60000
- c) 50000
- d) 45000

**15.** What does this query return?
```sql
SELECT AVG(salary) FROM Employee WHERE dept = 'HR';
```
- a) 22500
- b) NULL
- c) An error
- d) 45000

**16.** How many rows does this self join return?
```sql
SELECT e.name, m.name
FROM Employee e
JOIN Employee m ON e.manager_id = m.emp_id
WHERE m.name = 'Rahim';
```
- a) 2
- b) 3
- c) 4
- d) 5

**17.** What is the first row returned by this query?
```sql
SELECT dept, SUM(salary)
FROM Employee
GROUP BY dept
ORDER BY SUM(salary) DESC;
```
- a) HR, 45000
- b) Finance, 50000
- c) IT, 180000
- d) IT, 60000

**18.** What does this query return?
```sql
SELECT COUNT(*) FROM Employee
WHERE salary BETWEEN 45000 AND 60000;
```
- a) 4
- b) 2
- c) 3
- d) 5

**19.** Which names does this query return?
```sql
SELECT name FROM Employee
WHERE salary > ALL (SELECT salary FROM Employee WHERE dept = 'Finance');
```
- a) Rahim only
- b) Rahim, Karim, Tanvir, Mitu
- c) Karim and Tanvir
- d) Rahim and Mitu

**20.** Table A has 4 rows and table B has 3 rows. How many rows does `SELECT * FROM A CROSS JOIN B;` return?
- a) 7
- b) 12
- c) 4
- d) 3

**21.** Customers has 5 rows (id 1 to 5). Orders has 4 rows with customer_id values 1, 1, 2, 3. How many rows does this query return?
```sql
SELECT c.id, o.order_id
FROM Customers c
LEFT JOIN Orders o ON c.id = o.customer_id;
```
- a) 4
- b) 5
- c) 6
- d) 9

**22.** Using the same Customers and Orders tables, which query lists customers who have placed no orders?
- a) `SELECT c.id FROM Customers c LEFT JOIN Orders o ON c.id = o.customer_id WHERE o.customer_id IS NULL;`
- b) `SELECT c.id FROM Customers c INNER JOIN Orders o ON c.id = o.customer_id WHERE o.customer_id IS NULL;`
- c) `SELECT c.id FROM Customers c LEFT JOIN Orders o ON c.id = o.customer_id WHERE o.customer_id = NULL;`
- d) `SELECT c.id FROM Customers c RIGHT JOIN Orders o ON c.id = o.customer_id WHERE c.id IS NULL;`

**23.** Table X has column v with values 1, 2, 2, 3. Table Y has column v with values 2, 3, 4. How many rows do `SELECT v FROM X UNION SELECT v FROM Y` and `SELECT v FROM X UNION ALL SELECT v FROM Y` return, respectively?
- a) 7 and 4
- b) 4 and 4
- c) 5 and 7
- d) 4 and 7

**24.** Table A has id values 1, 2, 3. Table B has id values 2, 3, 4, 5. How many rows does `A FULL OUTER JOIN B ON A.id = B.id` return?
- a) 7
- b) 5
- c) 2
- d) 12

**25.** Which constraint ensures that a customer's age is at least 18?
- a) CHECK
- b) UNIQUE
- c) DEFAULT
- d) NOT NULL

**26.** A PRIMARY KEY constraint on a column implies:
- a) UNIQUE only, NULLs allowed
- b) NOT NULL only
- c) both UNIQUE and NOT NULL
- d) a FOREIGN KEY

**27.** Which statement correctly adds a new column email to the Employee table?
- a) `UPDATE Employee ADD email VARCHAR(100);`
- b) `INSERT COLUMN email INTO Employee;`
- c) `MODIFY TABLE Employee ADD email;`
- d) `ALTER TABLE Employee ADD email VARCHAR(100);`

**28.** Which statement raises the salary of every IT employee by 10%?
- a) `ALTER TABLE Employee SET salary = salary * 1.10 WHERE dept = 'IT';`
- b) `UPDATE Employee SET salary = salary * 1.10 WHERE dept = 'IT';`
- c) `UPDATE Employee salary = salary + 10% WHERE dept = 'IT';`
- d) `MODIFY Employee SET salary = salary * 1.10 WHERE dept = 'IT';`

**29.** Account 1 has balance 1000 before this runs. What is its balance afterwards?
```sql
START TRANSACTION;
UPDATE Account SET balance = balance - 200 WHERE id = 1;
SAVEPOINT s1;
UPDATE Account SET balance = balance - 300 WHERE id = 1;
ROLLBACK TO s1;
COMMIT;
```
- a) 800
- b) 500
- c) 1000
- d) 700

**30.** Using the Employee table from Q12–19:
```sql
CREATE VIEW HighPaid AS
SELECT name, salary FROM Employee WHERE salary > 55000;

SELECT COUNT(*) FROM HighPaid;
```
What does the second statement return?
- a) 6
- b) 3
- c) 2
- d) 0

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | a | TRUNCATE is DDL. UPDATE and INSERT are DML, COMMIT is TCL. |
| 2 | c | Data Control Language = GRANT, REVOKE. |
| 3 | b | TRUNCATE empties the table, keeps its structure, no WHERE. DELETE is DML and accepts WHERE. |
| 4 | d | DROP removes rows and structure. |
| 5 | c | FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY. That is why a SELECT alias cannot be used in WHERE. |
| 6 | a | WHERE runs before grouping, so aggregates are not yet available; use HAVING AVG(salary) > 40000. |
| 7 | d | `A` then `_` (exactly one char) then `%` (zero or more) → starts with A, length ≥ 2. |
| 8 | b | `_` = any one first character, then `a`, then anything. |
| 9 | c | `= NULL` evaluates to UNKNOWN for every row → empty result. Use `IS NULL`. |
| 10 | a | COUNT(*) = 4 rows; COUNT(x) skips NULL = 3; AVG = 60 / 3 = 20. Trap: 60 / 4 = 15. |
| 11 | b | Distinct values: IT, HR, Finance. |
| 12 | d | IT has 3, HR has 2, Finance has 1 → IT and HR pass → 2 rows. |
| 13 | a | Max is 70000; the largest salary below it is 60000 (second highest). |
| 14 | c | Distinct non-null salaries descending: 70000, 60000, 50000, 45000. OFFSET 2 skips two → 50000 (3rd highest). |
| 15 | d | HR salaries are 45000 and NULL; AVG ignores NULL → 45000 / 1 = 45000. |
| 16 | b | Rahim is emp_id 1; rows with manager_id 1: Karim, Salma, Tanvir → 3. |
| 17 | c | IT = 70000 + 50000 + 60000 = 180000; Finance 50000; HR 45000 (NULL ignored). Highest first → IT, 180000. |
| 18 | a | BETWEEN is inclusive: 50000, 45000, 50000, 60000 → 4. 70000 is out; NULL is never counted. |
| 19 | d | Subquery returns 50000. > ALL means greater than every value → 70000 (Rahim) and 60000 (Mitu). |
| 20 | b | Cross join = 4 × 3 = 12. |
| 21 | c | Customer 1 → 2 rows, 2 → 1, 3 → 1, 4 → 1 (NULL), 5 → 1 (NULL) = 6. An inner join would give 4. |
| 22 | a | LEFT JOIN keeps unmatched customers with NULL order columns; filter with IS NULL. (b) inner join never produces NULLs; (c) `= NULL` is never true; (d) finds orders with no customer. |
| 23 | d | UNION removes duplicates → {1, 2, 3, 4} = 4. UNION ALL keeps all 4 + 3 = 7. |
| 24 | b | Matches: 2, 3 (2 rows) + unmatched A: 1 (1 row) + unmatched B: 4, 5 (2 rows) = 5. |
| 25 | a | `CHECK (age >= 18)`. |
| 26 | c | Primary key = UNIQUE + NOT NULL (entity integrity). |
| 27 | d | Structure changes use ALTER TABLE … ADD. |
| 28 | b | Data changes use UPDATE … SET … WHERE. ALTER changes structure, not values. |
| 29 | a | 1000 − 200 = 800 at s1; the −300 is undone by ROLLBACK TO s1; COMMIT saves 800. |
| 30 | c | salary > 55000: Rahim 70000, Mitu 60000 → 2. A view is evaluated from the base table. |

</details>
