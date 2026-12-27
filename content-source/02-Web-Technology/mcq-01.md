# Web Technology — MCQ Set 01

> 25 questions · ~17 minutes · write your answers on the line at the bottom, then open the key.

**1.** In `https://pay.shop.com/bill?id=9#total`, which part is never sent to the server?
- a) `pay.shop.com`
- b) `/bill`
- c) `id=9`
- d) `total`

**2.** A page has 1 HTML file, 3 stylesheets and 5 images, and nothing is cached. How many HTTP requests load it?
- a) 9
- b) 8
- c) 5
- d) 1

**3.** That page loads over one persistent connection, one request at a time. How many RTTs, including TCP setup?
- a) 18
- b) 9
- c) 10
- d) 11

**4.** Which method is idempotent but not safe?
- a) GET
- b) PUT
- c) POST
- d) HEAD

**5.** A report request is queued and will be ready in ten minutes. The best status code is:
- a) 200
- b) 201
- c) 204
- d) 202

**6.** A user registers with an email that already exists. The most specific code is:
- a) 404
- b) 405
- c) 409
- d) 503

**7.** Nginx waits for the application server, which never answers. Nginx returns:
- a) 504
- b) 502
- c) 500
- d) 408

**8.** Which header value forbids storing a response at all?
- a) `no-cache`
- b) `no-store`
- c) `private`
- d) `max-age=60`

**9.** A stale cached file has not changed on the server. The server replies:
- a) 200 with the file
- b) 301 with a link
- c) 204 with no file
- d) 304 with no body

**10.** Which element suits a news story that makes sense by itself?
- a) `<article>`
- b) `<section>`
- c) `<aside>`
- d) `<div>`

**11.** An input field is filled in, but the server never receives it. The likely cause is a missing:
- a) `id`
- b) `class`
- c) `name`
- d) `label`

**12.** Which selector has the highest specificity?
- a) `.a .b .c`
- b) `#menu`
- c) `div ul li a`
- d) `.nav a:hover`

**13.** `width: 300px; padding: 20px; border: 2px solid` with the default box-sizing. The visible width is:
- a) 300px
- b) 322px
- c) 340px
- d) 344px

**14.** Mobile-first CSS normally adds rules for larger screens with:
- a) `min-width` queries
- b) `max-width` queries
- c) `orientation` queries
- d) `print` queries

**15.** What does `"7" - 2 + "1"` give in JavaScript?
- a) `6`
- b) `"721"`
- c) `"51"`
- d) `NaN`

**16.** Which property shows user input without treating it as markup?
- a) `innerHTML`
- b) `outerHTML`
- c) `textContent`
- d) `className`

**17.** Which jQuery call puts the returned HTML into the selected element?
- a) `$.get()`
- b) `$.ajax()`
- c) `$.post()`
- d) `.load()`

**18.** `fetch()` receives a 500 response. What happens to its promise?
- a) It is rejected
- b) It is resolved
- c) It stays pending
- d) It is retried

**19.** Which cookie attribute stops JavaScript from reading the cookie?
- a) `HttpOnly`
- b) `Secure`
- c) `SameSite`
- d) `Domain`

**20.** A hidden form on another site uses a victim's logged-in session. This attack is:
- a) XSS
- b) SQL injection
- c) CSRF
- d) Clickjacking

**21.** Which has the same origin as `https://bank.com/login`?
- a) `http://bank.com/login`
- b) `https://bank.com/help`
- c) `https://www.bank.com/login`
- d) `https://bank.com:8443/login`

**22.** In MVC, which part first handles the user's request?
- a) Model
- b) View
- c) Database
- d) Controller

**23.** In .NET, IL is converted to machine code by the:
- a) CTS rules
- b) C# compiler
- c) JIT compiler
- d) Class library

**24.** A DataReader in ADO.NET is:
- a) Forward only and read only
- b) Editable and disconnected
- c) Able to move in any direction
- d) A copy of tables in memory

**25.** A SOAP service describes its operations in a:
- a) JSON file
- b) WSDL file
- c) Proto file
- d) CSS file

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | d | The fragment is used only by the browser |
| 2 | a | 1 + 3 + 5 = 9 |
| 3 | c | 1 RTT for TCP setup + 9 requests |
| 4 | b | PUT changes data, but repeating it gives the same state |
| 5 | d | 202 Accepted = the work will finish later |
| 6 | c | 409 Conflict = clash with existing data |
| 7 | a | 504 = no reply in time; 502 = an invalid reply |
| 8 | b | `no-cache` allows storing but needs a check before use |
| 9 | d | 304 Not Modified |
| 10 | a | `<article>` is self-contained |
| 11 | c | Only fields with a `name` are submitted |
| 12 | b | One id beats any number of classes |
| 13 | d | 300 + 40 + 4 |
| 14 | a | Small-screen rules are the base; `min-width` adds to them |
| 15 | c | `"7" - 2` is the number 5; adding `"1"` joins as text |
| 16 | c | `textContent` does not parse HTML |
| 17 | d | `$("#x").load(url)` inserts the result |
| 18 | b | Only network failure rejects it; check `res.ok` |
| 19 | a | `Secure` means HTTPS only; `SameSite` limits cross-site sending |
| 20 | c | The browser attaches the victim's cookie |
| 21 | b | Same scheme, host and port; only the path differs |
| 22 | d | The controller then calls the model and selects the view |
| 23 | c | The CLR's JIT compiler does this at run time |
| 24 | a | The others describe a DataSet |
| 25 | b | Web Services Description Language |

</details>
