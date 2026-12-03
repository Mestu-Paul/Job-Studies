# Web Technology — MCQ Set 01: HTML/CSS/JS, HTTP, REST & web architecture

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** HTML stands for:
- a) Hyper Transfer Markup Language
- b) HighText Machine Language
- c) HyperText Markup Language
- d) Hyperlink Text Management Language

**2.** AJAX stands for:
- a) Asynchronous Java And XHTML
- b) Asynchronous JavaScript And XML
- c) Advanced JavaScript And XML
- d) Asynchronous JSON And XML

**3.** DOM stands for:
- a) Data Object Model
- b) Document Oriented Markup
- c) Dynamic Object Management
- d) Document Object Model

**4.** Which HTML tag creates a hyperlink to another page?
- a) `<a>`
- b) `<link>`
- c) `<href>`
- d) `<url>`

**5.** Which attribute of `<img>` supplies text that is shown if the image fails to load and is read aloud by screen readers?
- a) `title`
- b) `alt`
- c) `src`
- d) `href`

**6.** When a user submits `<form action="/search" method="get">`, the form fields are sent:
- a) In the HTTP request body
- b) In a cookie
- c) Appended to the URL as a query string
- d) Encrypted automatically by the browser

**7.** Which is a characteristic of a microservices architecture?
- a) Each service is independently deployable and ideally owns its own database
- b) All modules are packaged and deployed as one binary
- c) All services must be written in the same programming language
- d) Services never communicate over the network

**8.** What colour is the text "Welcome" displayed in?

```html
<style>
  p      { color: blue; }
  .note  { color: green; }
  #intro { color: red; }
</style>
<p id="intro" class="note">Welcome</p>
```

- a) Blue
- b) Green
- c) Black
- d) Red

**9.** What does this JavaScript print?

```javascript
console.log("5" == 5, "5" === 5);
```

- a) `true true`
- b) `false false`
- c) `true false`
- d) `false true`

**10.** Which of the following is valid JSON?
- a) `{"name": "Rahim", "age": 30, "active": true}`
- b) `{'name': 'Rahim', 'age': 30}`
- c) `{name: "Rahim", age: 30}`
- d) `{"name": "Rahim", "age": 30,}`

**11.** Which HTTP method is NOT idempotent?
- a) GET
- b) PUT
- c) DELETE
- d) POST

**12.** Which HTTP method is intended for a partial update of a resource (e.g., changing only a customer's phone number)?
- a) PUT
- b) PATCH
- c) POST
- d) HEAD

**13.** A client sends `POST /api/accounts` and the server successfully creates a new account. The most appropriate status code is:
- a) 201 Created
- b) 202 Accepted
- c) 204 No Content
- d) 304 Not Modified

**14.** A client requests a large annual statement. The server queues the job for background processing and responds immediately, before the report exists. The most appropriate status code is:
- a) 200 OK
- b) 201 Created
- c) 202 Accepted
- d) 204 No Content

**15.** A browser sends a request with `If-None-Match: "a1b2c3"`. The resource's current ETag is still `"a1b2c3"`. The server responds with:
- a) 200 OK
- b) 301 Moved Permanently
- c) 204 No Content
- d) 304 Not Modified

**16.** Nginx, acting as a reverse proxy, forwards a request to an application server that does not reply within the configured timeout. Nginx returns:
- a) 502 Bad Gateway
- b) 504 Gateway Timeout
- c) 500 Internal Server Error
- d) 408 Request Timeout

**17.** A bank moves its website permanently to a new domain and wants browsers and search engines to update their links. The redirect should use:
- a) 302 Found
- b) 304 Not Modified
- c) 301 Moved Permanently
- d) 307 Temporary Redirect

**18.** WordPress is best described as:
- a) A content management system (CMS) written in PHP
- b) A web server
- c) A relational database
- d) A JavaScript front-end framework

**19.** Which REST constraint requires that every request carries all the information needed to process it, with no client context stored on the server between requests?
- a) Cacheable
- b) Layered system
- c) Uniform interface
- d) Stateless

**20.** Which statement about SOAP and REST is correct?
- a) REST is a protocol that allows only XML
- b) SOAP is a protocol that uses XML messages and is described by WSDL; REST is an architectural style
- c) SOAP requires JSON payloads
- d) REST services must be described by WSDL

**21.** gRPC is built on:
- a) HTTP/2 and Protocol Buffers
- b) HTTP/1.0 and XML
- c) SMTP and JSON
- d) UDP and HTML

**22.** A treasury dashboard must push live exchange rates to the browser instantly over a single persistent, two-way connection. The best technology is:
- a) SOAP
- b) FTP
- c) Reloading the full page every second
- d) WebSocket

**23.** A successful WebSocket opening handshake returns which HTTP status code?
- a) 100 Continue
- b) 101 Switching Protocols
- c) 200 OK
- d) 426 Upgrade Required

**24.** Which statement about server-side sessions is correct?
- a) All session data is stored inside the browser's cookie
- b) Sessions make the HTTP protocol itself stateful
- c) Session data is kept on the server; the browser holds only a session ID, usually in a cookie
- d) Sessions can never expire

**25.** Which client-side storage is sent automatically to the server with every HTTP request to its domain?
- a) Cookies
- b) localStorage
- c) sessionStorage
- d) IndexedDB

**26.** In the MVC pattern, which component receives the incoming request, calls the model and selects the view?
- a) Model
- b) Controller
- c) View
- d) Template

**27.** Which of the following is NOT a web server?
- a) Apache HTTP Server
- b) Nginx
- c) PHP
- d) IIS

**28.** Nginx is placed in front of three application servers, distributing incoming requests among them and terminating TLS. In this role Nginx is acting as a:
- a) Forward proxy
- b) DNS server
- c) Database server
- d) Reverse proxy / load balancer

**29.** In the URL `https://www.bank.example:8443/loan/apply?type=home#faq`, what is the path?
- a) `www.bank.example`
- b) `/loan/apply`
- c) `type=home`
- d) `faq`

**30.** A page showing a customer's account statement must never be stored by the browser or any proxy cache. Which header value should be used?
- a) `Cache-Control: public, max-age=86400`
- b) `Cache-Control: no-cache`
- c) `Cache-Control: no-store`
- d) `Cache-Control: public, max-age=0`

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | c | HyperText Markup Language |
| 2 | b | Asynchronous JavaScript And XML (today usually JSON is exchanged) |
| 3 | d | Document Object Model: the page as a tree that scripts can change |
| 4 | a | `<a href="...">` = anchor/hyperlink; `<link>` attaches resources such as stylesheets in `<head>` |
| 5 | b | `alt` = alternative text; `title` is a tooltip |
| 6 | c | GET puts `name=value` pairs in the URL query string; POST uses the body |
| 7 | a | Independent deployment and database per service; polyglot is allowed; services talk via REST/gRPC/queues |
| 8 | d | Specificity: id (#intro) > class (.note) > element (p) → red |
| 9 | c | `==` converts types ("5" → 5) → true; `===` also compares type → false |
| 10 | a | JSON needs double-quoted keys and strings, no trailing comma; `true` is a valid literal |
| 11 | d | Repeating POST can create duplicates; GET, PUT, DELETE are idempotent |
| 12 | b | PATCH = partial modification; PUT replaces the whole resource |
| 13 | a | 201 Created (with a `Location` header) for successful creation |
| 14 | c | 202 Accepted = received, processing not finished yet |
| 15 | d | ETag matches → 304 Not Modified, no body; browser uses its cached copy |
| 16 | b | Upstream didn't answer in time → 504; 502 is an invalid response from upstream; 408 is a slow client |
| 17 | c | 301 = permanent (cached, SEO transfers); 302/307 are temporary |
| 18 | a | WordPress = PHP-based CMS; it runs on a web server such as Apache/Nginx with MySQL |
| 19 | d | Stateless constraint: the server keeps no session state between requests |
| 20 | b | SOAP = XML protocol with WSDL contract; REST = style, usually JSON over HTTP |
| 21 | a | gRPC uses HTTP/2 transport and Protocol Buffers serialisation |
| 22 | d | WebSocket = persistent full-duplex channel; ideal for live tickers |
| 23 | b | Server accepts `Upgrade: websocket` with 101 Switching Protocols |
| 24 | c | HTTP stays stateless; the session ID in a cookie lets the server look up stored state |
| 25 | a | Cookies are attached automatically; Web Storage and IndexedDB are read only by JavaScript |
| 26 | b | Controller handles input/requests; model = data/logic; view = presentation |
| 27 | c | PHP is a server-side language run by a web server (via module or PHP-FPM) |
| 28 | d | Proxy on the server side that hides and balances backend servers = reverse proxy |
| 29 | b | Host = www.bank.example, port = 8443, path = /loan/apply, query = type=home, fragment = faq |
| 30 | c | `no-store` forbids storing; `no-cache` allows storing but forces revalidation (trap) |

</details>
