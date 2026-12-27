# 1. HTTP, URL, Status Codes and Caching

## Parts of a URL

### What happens

A **URL** tells the browser which protocol to use, which machine to contact and what to ask for. Take `https://loans.examplebank.com:8443/apply/form.php?type=home&year=5#documents`.

The **scheme** is `https`. The **host** is `loans.examplebank.com`, which DNS turns into an IP address. The **port** is `8443`; if it is left out, the browser uses 443 for https and 80 for http. The **path** is `/apply/form.php`. The **query string** `type=home&year=5` passes values to the server. The **fragment** `documents` names a position in the page. The browser uses the fragment itself and never sends it to the server.

### Key points

- Order: scheme, host, port, path, query, fragment.
- `?` starts the query string, `&` separates pairs, `#` starts the fragment.

## The request-response cycle

### What happens

1. The browser asks DNS for the IP address of the host.
2. It opens a TCP connection to that address.
3. For HTTPS, client and server perform a TLS handshake. The server proves its identity with a certificate, and both agree on encryption keys.
4. The browser sends a request: a method, a path, headers and sometimes a body.
5. The server does the work and returns a status code, headers and usually a body.
6. The browser reads the HTML, finds links to stylesheets, scripts and images, and sends a request for each one.

HTTP is **stateless**: the server treats each request separately and does not remember the previous one.

### Key points

- HTTP is an application-layer protocol. HTTP/1.1 and HTTP/2 use TCP. HTTP/3 uses QUIC over UDP.
- HTTPS gives **confidentiality** (encryption), **integrity** (changes are detected) and **server authentication** (certificate).
- HTTPS does not make the application itself safe. SQL injection works over HTTPS too.

## Counting requests and round trips

### What happens

A page has one HTML file, 2 stylesheets, 1 script and 3 images. The HTML needs one request and the other 6 objects need one each, so the total is **7 requests**. If the browser already holds fresh copies of the 3 images, only 4 requests are sent.

Time is often asked in **round-trip times (RTT)**. Opening a TCP connection takes 1 RTT, and each request with its response takes 1 RTT.

- **Non-persistent**, one after another: every object needs a new connection, so 7 × 2 = 14 RTT.
- **Persistent**, one request at a time: one connection is reused, so 1 + 7 = 8 RTT.

### Key points

- Requests = 1 (HTML) + number of separate objects not in the cache.
- HTTP/1.1 connections are persistent by default. HTTP/2 also sends many requests at once on one connection (**multiplexing**).

## Methods

### What happens

The method states the purpose of the request. Two properties matter. A **safe** method does not change data. An **idempotent** method leaves the server in the same state whether it is sent once or many times.

Suppose the network fails and the client does not know whether its request arrived. Repeating `PUT /customers/7` with the same data is harmless, because the record ends up the same. Repeating `POST /transfers` may create a second transfer. This is why payment systems attach a unique key to each POST and ignore repeats.

### Key points

| Method | Purpose | Safe | Idempotent |
|---|---|---|---|
| GET | Read | Yes | Yes |
| HEAD | Read headers only | Yes | Yes |
| OPTIONS | Ask what is allowed | Yes | Yes |
| POST | Submit or create | No | No |
| PUT | Replace the whole resource | No | Yes |
| PATCH | Change part of a resource | No | Not guaranteed |
| DELETE | Remove | No | Yes |

- **GET** puts data in the URL: it stays in history and logs, can be bookmarked and is easily cached.
- **POST** puts data in the body: suitable for large or sensitive data. It is still readable on the network unless HTTPS is used.

## Status codes

### What happens

The first digit gives the class. To pick the exact code, ask who must act. If the client must change something, it is 4xx. If the request was fine but the server failed, it is 5xx.

### Key points

| Code | Phrase | Use when |
|---|---|---|
| 101 | Switching Protocols | Changing to WebSocket |
| 200 | OK | Normal success |
| 201 | Created | A new resource was made |
| 202 | Accepted | Work will finish later |
| 204 | No Content | Success with an empty body |
| 301 | Moved Permanently | The address changed for good |
| 302 | Found | Temporary redirect |
| 304 | Not Modified | The cached copy is still valid |
| 400 | Bad Request | The request cannot be understood |
| 401 | Unauthorized | Not logged in, or the token is invalid |
| 403 | Forbidden | Identity known, permission missing |
| 404 | Not Found | No such resource |
| 405 | Method Not Allowed | The path exists, but not for this method |
| 409 | Conflict | Clashes with current data, such as a duplicate |
| 413 | Content Too Large | The upload exceeds the limit |
| 415 | Unsupported Media Type | The body format is not accepted |
| 429 | Too Many Requests | Rate limit reached |
| 500 | Internal Server Error | Unhandled error in the application |
| 502 | Bad Gateway | The proxy got an invalid reply from the server behind it |
| 503 | Service Unavailable | Overload or maintenance |
| 504 | Gateway Timeout | The proxy got no reply in time |

- 401 asks "who are you?". 403 says "I know who you are, but no".
- 406 concerns the format the client wants to **receive**. 415 concerns the format it **sent**.

## Web caching

### What happens

A **cache** keeps a copy of a response so the next request can be answered without going back to the origin server. The copy may be in the browser, in a proxy, in a CDN near the user, or in a reverse proxy at the server.

A server sends a logo with `Cache-Control: max-age=86400` and `ETag: "v7"`. For one day the browser uses its copy without asking. After that the copy is **stale**, so the browser asks again with `If-None-Match: "v7"`. If the logo has not changed, the server replies **304** with no body, and the browser keeps using its copy.

Not every request can be served this way. The first request for an object finds nothing in the cache. An account statement is personal and must not be stored in a shared cache. Requests that change data must reach the server.

### Key points

- Benefits: faster pages, less bandwidth, less server load.
- `no-store` = never keep a copy. `no-cache` = keep it, but check with the server before each use. `private` = only the browser may keep it.
- Not normally cached: the first request, expired copies, personal pages, POST requests, `no-store` responses.
