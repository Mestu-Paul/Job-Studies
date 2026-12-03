# Web Technology — Notes

## What recent exams ask

- Full forms: HTML, CSS, DOM, API, URL/URI, JSON, XML, AJAX, HTTP/HTTPS, REST, SOAP, CMS, MVC.
- Basic HTML tags and attributes (`<a href>`, `<img src alt>`, `<form action method>`, `<input>`, tables, lists); CSS selectors; what JavaScript/DOM does.
- HTTP methods and their properties (safe, idempotent); which method creates vs updates vs partially updates.
- HTTP status codes by number, including scenario style ("POST created a resource → ?", "gateway timed out → ?").
- REST constraints (stateless, client–server, cacheable, uniform interface, layered system), SOAP vs REST, gRPC, WebSocket.
- Cookies vs sessions vs local storage; HTTP being stateless.
- MVC roles (controller handles the request); microservices basics.
- Web servers (Apache, Nginx as reverse proxy/load balancer, IIS); languages vs servers (PHP is a language, not a web server).
- Browser caching headers; URL parts (scheme, host/domain, port, path, query, fragment).
- CMS and frameworks (WordPress, Drupal, Joomla; Django, Laravel, Spring, React, Angular).

---

## 1. Full forms

| Abbr. | Full form | Note |
|---|---|---|
| HTML | HyperText Markup Language | Structure; markup, not programming |
| CSS | Cascading Style Sheets | Presentation |
| JS | JavaScript | Behaviour; runs in browser (and Node.js server-side) |
| DOM | Document Object Model | Tree of the page that JS manipulates |
| HTTP | HyperText Transfer Protocol | Port 80; stateless, request–response, application layer |
| HTTPS | HTTP Secure (HTTP over TLS) | Port 443 |
| URL | Uniform Resource Locator | Address with access method (a URL is a URI) |
| URI | Uniform Resource Identifier | Identifies a resource |
| URN | Uniform Resource Name | Name only, e.g. `urn:isbn:...` |
| API | Application Programming Interface | — |
| JSON | JavaScript Object Notation | Lightweight data format |
| XML | eXtensible Markup Language | User-defined tags; used by SOAP |
| AJAX | Asynchronous JavaScript And XML | Update part of a page without full reload (XMLHttpRequest / fetch) |
| REST | REpresentational State Transfer | Architectural style (Roy Fielding, 2000) |
| SOAP | Simple Object Access Protocol | XML-only messaging protocol |
| WSDL | Web Services Description Language | Describes a SOAP service |
| gRPC | gRPC Remote Procedure Call | Google; HTTP/2 + Protocol Buffers |
| CMS | Content Management System | WordPress, Drupal, Joomla |
| MVC | Model–View–Controller | Design pattern |
| CDN | Content Delivery Network | Edge caches near users |
| SPA | Single-Page Application | React, Angular, Vue |
| PWA | Progressive Web App | Installable, offline via service worker |
| W3C | World Wide Web Consortium | Web standards body (Tim Berners-Lee) |
| WWW | World Wide Web | Invented by Tim Berners-Lee, 1989 at CERN |
| CORS | Cross-Origin Resource Sharing | Server header allowing other origins |
| CGI | Common Gateway Interface | Old way for server to run programs |
| SEO | Search Engine Optimization | — |
| WYSIWYG | What You See Is What You Get | Visual editors |

## 2. HTML essentials

| Tag | Use |
|---|---|
| `<!DOCTYPE html>` | Declares HTML5 |
| `<html>`, `<head>`, `<body>` | Document skeleton; `<title>`, `<meta>`, `<link>` go in head |
| `<h1>`…`<h6>` | Headings (h1 largest) |
| `<p>`, `<br>`, `<hr>` | Paragraph, line break, horizontal rule (`<br>`, `<hr>`, `<img>`, `<input>` are empty/void elements) |
| `<a href="url" target="_blank">` | Hyperlink; `target="_blank"` opens new tab; `href="#id"` jumps within page; `mailto:` for email |
| `<img src="x.png" alt="text">` | Image; `alt` = text if image fails / for screen readers |
| `<ul>` / `<ol>` / `<li>` | Unordered (bullets) / ordered (numbers) list / item; `<dl><dt><dd>` = description list |
| `<table><tr><th><td>` | Table, row, header cell, data cell; `colspan`, `rowspan` |
| `<form action="/login" method="post">` | Form; `action` = where to send, `method` = GET/POST |
| `<input type="text/password/email/checkbox/radio/submit/file/hidden">` | Inputs; `name` attribute is the key sent to server |
| `<select><option>`, `<textarea>`, `<button>`, `<label for>` | Form controls |
| `<div>` (block) vs `<span>` (inline) | Generic containers |
| `<script src>`, `<link rel="stylesheet" href>`, `<style>` | JS, external CSS, internal CSS |
| HTML5 semantic | `<header> <nav> <main> <section> <article> <aside> <footer>`; media `<audio> <video> <canvas>` |
| `<iframe>` | Embed another page |

- File upload form needs `method="post"` and `enctype="multipart/form-data"`.
- GET form puts fields in URL query string (visible, bookmarkable, length-limited) — never for passwords.
- HTML comments: `<!-- ... -->`.

## 3. CSS & JavaScript essentials

- CSS three ways: **inline** (`style=""`) > **internal** (`<style>`) > **external** (`.css` file via `<link>`); highest priority = inline (then `!important` overrides all).
- Specificity: inline > **#id** > **.class** / attribute / pseudo-class > element. Selector `#main` (id), `.btn` (class), `p` (element), `*` (universal), `div p` (descendant), `div > p` (child).
- Box model (inside → out): **content → padding → border → margin**.
- `display: none` removes element from layout; `visibility: hidden` hides but keeps space.
- `position`: static (default), relative, absolute, fixed, sticky. Layout: Flexbox (1-D), Grid (2-D). Responsive: media queries `@media (max-width: 600px)`.
- JS: `let`/`const` (block scope) vs `var` (function scope); `===` strict equality (no type conversion), `==` converts types (`"5" == 5` is true, `"5" === 5` false). `typeof null` → `"object"`.
- DOM: `document.getElementById("x")`, `querySelector(".c")`, `element.innerHTML`, `addEventListener("click", fn)`.
- JSON: `JSON.parse(text)` → object; `JSON.stringify(obj)` → text. JSON keys must be in **double quotes**; no comments; types: string, number, boolean, null, object, array.
- JSON vs XML: JSON lighter, native to JS; XML supports attributes, namespaces, schemas (XSD), used by SOAP.

## 4. URL anatomy

Example: `https://www.bank.example:8443/accounts/view.php?id=42&type=sav#summary`

| Part | Value in example |
|---|---|
| Scheme (protocol) | `https` |
| Host (domain) | `www.bank.example` |
| Port | `8443` (omitted → default) |
| Path | `/accounts/view.php` |
| Query string | `id=42&type=sav` |
| Fragment | `summary` |

- Default ports: http 80, https 443. Domain parts: `www` subdomain, `bank` second-level, `.example` TLD.
- **Fragment (`#...`) is not sent to the server** — handled by the browser.
- Query string starts with `?`, pairs separated by `&`. Spaces encoded as `%20` (or `+` in forms).
- **Same origin** = same scheme + host + port.

## 5. HTTP

- Stateless, request–response, text-based (HTTP/1.1), over TCP. HTTP/2: binary, multiplexing, header compression (HPACK), server push. HTTP/3: over **QUIC (UDP)**.
- Request: method + path + version, headers, blank line, optional body. Response: version + status code + reason, headers, body.

### Methods

| Method | Purpose | Safe | Idempotent | Body |
|---|---|---|---|---|
| GET | Read resource | Yes | Yes | No (normally) |
| HEAD | Like GET, headers only | Yes | Yes | No |
| OPTIONS | Which methods allowed (CORS preflight) | Yes | Yes | — |
| POST | Create / submit data / non-idempotent action | No | **No** | Yes |
| PUT | **Replace** whole resource (or create at known URI) | No | **Yes** | Yes |
| PATCH | **Partial** update | No | Not guaranteed | Yes |
| DELETE | Remove | No | **Yes** | — |
| TRACE / CONNECT | Loop-back test / tunnel (proxy for HTTPS) | — | — | — |

- **Safe** = doesn't change server state. **Idempotent** = repeating the same request gives the same server state as doing it once. All safe methods are idempotent; PUT and DELETE are idempotent but not safe; **POST is neither**.
- CRUD ↔ HTTP: Create = POST, Read = GET, Update = PUT/PATCH, Delete = DELETE.

### Status codes

| Class | Meaning |
|---|---|
| 1xx | Informational (100 Continue, 101 Switching Protocols — WebSocket upgrade) |
| 2xx | Success |
| 3xx | Redirection |
| 4xx | Client error |
| 5xx | Server error |

| Code | Meaning | Typical scenario |
|---|---|---|
| 200 OK | Success | GET returns data |
| **201 Created** | New resource created | POST created an account; `Location` header points to it |
| **202 Accepted** | Accepted, processing later (async) | Bulk report queued |
| **204 No Content** | Success, empty body | Successful DELETE or PUT with nothing to return |
| **301 Moved Permanently** | Permanent redirect (cached, SEO moves) | http → https forever |
| **302 Found** | Temporary redirect | Redirect after login |
| 303 See Other | Redirect to GET after POST | — |
| **304 Not Modified** | Cached copy still valid (conditional GET with `If-None-Match`/`If-Modified-Since`) | Browser cache revalidation, no body |
| 307 / 308 | Temporary / permanent redirect **keeping the method** | — |
| **400 Bad Request** | Malformed request / invalid JSON | — |
| **401 Unauthorized** | Not authenticated (missing/invalid credentials) | No token |
| **403 Forbidden** | Authenticated but not allowed | Normal user hits admin URL |
| **404 Not Found** | Resource doesn't exist | Wrong URL |
| 405 Method Not Allowed | Method not supported for resource | DELETE on read-only resource |
| 408 Request Timeout | Client too slow | — |
| 409 Conflict | State conflict | Duplicate username |
| 415 Unsupported Media Type | Wrong Content-Type | — |
| 422 Unprocessable Content | Well-formed but semantically invalid | Validation errors |
| 429 Too Many Requests | Rate limit hit | — |
| **500 Internal Server Error** | Generic server bug/exception | — |
| 501 Not Implemented | Server doesn't support the functionality | — |
| **502 Bad Gateway** | Proxy/gateway got an **invalid response** from upstream | Nginx in front of crashed app server |
| **503 Service Unavailable** | Overloaded or under maintenance (temporary) | Maintenance window |
| **504 Gateway Timeout** | Proxy/gateway got **no response in time** from upstream | Slow backend |

### Useful headers

| Header | Purpose |
|---|---|
| `Content-Type` | Media type of body (`application/json`, `text/html`, `multipart/form-data`) |
| `Accept` | Media types the client wants |
| `Authorization` | Credentials, e.g. `Bearer <token>` |
| `Set-Cookie` / `Cookie` | Server sets / browser sends cookies |
| `Location` | Redirect target or URL of created resource |
| `Cache-Control` | `max-age=3600`, `no-cache` (must revalidate), `no-store` (never store), `public`, `private` |
| `ETag` + `If-None-Match` | Version tag → 304 if unchanged |
| `Last-Modified` + `If-Modified-Since` | Date-based revalidation |
| `Expires` | Old absolute-date expiry (overridden by `max-age`) |
| `Host` | Required in HTTP/1.1 (virtual hosting) |
| `User-Agent` | Client software |

- Trap: `no-cache` **does** allow storing but forces revalidation; `no-store` forbids storing — use for banking pages with sensitive data.

## 6. State: cookies, sessions, storage

| | Cookie | Server session | localStorage | sessionStorage |
|---|---|---|---|---|
| Stored at | Browser | **Server** (only session ID sent in a cookie) | Browser | Browser (per tab) |
| Size | ~4 KB each | Server-limited | ~5–10 MB | ~5 MB |
| Sent with every request | **Yes** (automatically) | ID only | No | No |
| Lifetime | Session or `Expires`/`Max-Age` | Until timeout/logout | Until cleared | Until tab closes |

- HTTP is stateless → cookies/sessions/tokens add state.
- Cookie flags: **Secure** (HTTPS only), **HttpOnly** (no JS access, anti-XSS theft), **SameSite**=Strict/Lax/None (anti-CSRF), Domain, Path.
- **JWT** = JSON Web Token: header.payload.signature (Base64URL); signed, **not encrypted** by default; used for stateless auth.

## 7. Web services & APIs

### REST constraints (Fielding)

1. **Client–server** (separation of concerns)
2. **Stateless** — each request carries all info needed; server keeps no client session
3. **Cacheable** — responses label themselves cacheable or not
4. **Uniform interface** — resources identified by URIs, manipulated through representations, self-descriptive messages, HATEOAS
5. **Layered system** — client can't tell if it talks to the end server or an intermediary (proxy, load balancer)
6. **Code on demand** (optional) — server may send executable code (JS)

- REST resources are **nouns** in URLs (`/accounts/42`), actions are HTTP verbs. Typically JSON over HTTP.

### SOAP vs REST vs gRPC vs GraphQL

| | SOAP | REST | gRPC | GraphQL |
|---|---|---|---|---|
| Type | **Protocol** | **Architectural style** | RPC framework | Query language |
| Format | **XML only** (envelope, header, body) | JSON, XML, others | **Protocol Buffers** (binary) | JSON |
| Transport | HTTP, SMTP, others | HTTP | **HTTP/2** | HTTP (usually single POST endpoint) |
| Contract | **WSDL** | OpenAPI/Swagger (optional) | `.proto` file | Schema |
| Strengths | WS-Security, ACID transactions, formal — banking/legacy | Simple, cacheable, scalable | Fast, streaming, microservice-to-microservice | Client picks exact fields (no over/under-fetching) |

### WebSocket

- **Full-duplex**, persistent connection over a single TCP connection; starts with HTTP `Upgrade: websocket` → **101 Switching Protocols**. URLs `ws://` and `wss://` (TLS).
- Use: chat, live stock/forex tickers, notifications, multiplayer games.
- vs polling (repeated requests) / long polling / **SSE** (Server-Sent Events, one-way server → client).

## 8. Architecture

### MVC

| Part | Role |
|---|---|
| **Model** | Data + business logic, talks to database |
| **View** | Presentation / UI (templates) |
| **Controller** | **Receives the user request**, calls the model, chooses the view |

- Frameworks: Django (Python; calls it MTV), Laravel (PHP), Spring MVC (Java), ASP.NET MVC (C#), Ruby on Rails.

### Monolith vs microservices

| Monolith | Microservices |
|---|---|
| One deployable unit | Many small, independently deployable services |
| Shared database | **Database per service** (ideally) |
| Scale whole app | Scale each service separately |
| Simple to start | Needs API gateway, service discovery, monitoring; network latency, distributed data consistency |

- Communicate via REST/gRPC (sync) or message queues — Kafka, RabbitMQ (async).
- **API gateway** = single entry point (routing, authentication, rate limiting). Containers (Docker) + orchestration (Kubernetes) are typical.

### Web servers & stack

| Software | What it is |
|---|---|
| **Apache HTTP Server** | Web server (process/thread per connection; `.htaccess`) |
| **Nginx** | Web server, event-driven; widely used as **reverse proxy**, load balancer, static file server |
| **IIS** | Microsoft's web server (Windows) |
| Tomcat | Java servlet container / web server |
| LiteSpeed, Caddy | Web servers |
| Node.js | JavaScript runtime (can build a server, not itself a web server product) |
| **PHP, Python, Java** | **Languages — not web servers** |
| MySQL, PostgreSQL | Databases |

- **Forward proxy** acts for clients (hides clients; office web filter). **Reverse proxy** acts for servers (hides servers; TLS termination, load balancing, caching) — Nginx, HAProxy.
- Stacks: **LAMP** = Linux, Apache, MySQL, PHP; **MEAN** = MongoDB, Express, Angular, Node.js; **MERN** = …React…
- Static site = same files for everyone; dynamic = generated per request (PHP, JSP, ASP.NET).
- Client-side: HTML, CSS, JS. Server-side: PHP, Python, Java, C#, Node.js.

### CMS & frameworks

| Category | Examples |
|---|---|
| CMS | **WordPress** (PHP, most popular), Drupal, Joomla |
| Front-end frameworks/libraries | React (library, Meta), Angular (framework, Google, TypeScript), Vue |
| Back-end frameworks | Django, Flask (Python), Laravel (PHP), Spring Boot (Java), Express (Node.js), ASP.NET Core |
| CSS frameworks | Bootstrap, Tailwind |

## 9. Browser & caching

- Browser fetch steps: DNS lookup → TCP handshake → TLS handshake (HTTPS) → HTTP request → response → parse HTML into DOM, CSS into CSSOM → render.
- Browser cache uses `Cache-Control`/`Expires` for freshness; when stale, revalidates with `ETag`/`Last-Modified` → **304** if unchanged.
- **CDN** caches static content at edge servers near users (lower latency, absorbs DDoS).
- Hard refresh (Ctrl+F5) bypasses the cache.

## Remember / traps

- **PHP is a language**, not a web server; Apache/Nginx/IIS are web servers.
- **POST → 201 Created**; async → **202**; delete with no body → **204**.
- **301 permanent**, **302 temporary**, **304 not modified (cache)**.
- **502 = bad/invalid response from upstream**, **504 = upstream timed out**, **503 = temporarily unavailable/overloaded**.
- **401 = who are you?**, **403 = I know you, still no**.
- **PUT idempotent, POST not**; PATCH = partial update.
- REST is a **style**, SOAP is a **protocol** (XML + WSDL).
- gRPC = **HTTP/2 + Protocol Buffers**.
- WebSocket = full-duplex, upgrade via **101**.
- AJAX's X = XML, but today usually JSON.
- Controller handles the request in MVC.
- Fragment `#` never reaches the server.
- `no-store` (don't keep) vs `no-cache` (keep but revalidate).
- Cookies are sent automatically with every request to their domain; localStorage is not.
