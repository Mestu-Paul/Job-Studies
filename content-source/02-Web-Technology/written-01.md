# Web Technology — Written Practice 01

6 questions, **10 marks** each. Write on paper first (10 minutes, later 6), then mark yourself with the marking points.

| Q | Topic | Score 1 | Score 2 |
|---|---|---|---|
| 1 | Loading an HTTPS page | | |
| 2 | Choosing status codes for an API | | |
| 3 | Caching policy | | |
| 4 | Responsive layout | | |
| 5 | XSS and CSRF | | |
| 6 | SOAP and REST | | |

---

## Q1. A customer types a bank's https address. Describe the steps until the page appears. What does HTTPS protect, and what does it not protect?

<details><summary>Answer</summary>

1. **DNS** gives the IP address of the host name.
2. The browser opens a **TCP** connection to port 443 with a three-way handshake.
3. In the **TLS handshake**, the server sends its certificate, the browser checks it, and both derive session keys.
4. The browser sends an encrypted **request**, such as `GET /`.
5. The server processes it and returns a **status code, headers and HTML**.
6. The browser builds the DOM, requests the stylesheets, scripts and images, and draws the page.

**Protects:** confidentiality, integrity, and authentication of the server, all while data is moving.

**Does not protect:** against weaknesses in the application (SQL injection, XSS), malware on the customer's device, or a phishing site that has its own valid certificate.

**Marking points:** six steps 6 · three protections 2 · two limits 2

</details>

## Q2. Design the responses of a loan application API. Give the method and status code for: submitting a new loan, submitting without logging in, a clerk trying to approve a loan, replacing a loan's details, and the database being down for maintenance.

<details><summary>Answer</summary>

| Case | Request | Code | Reason |
|---|---|---|---|
| New loan | `POST /loans` | 201 Created | A resource is made; `Location` gives its URL |
| Not logged in | `POST /loans` | 401 Unauthorized | Identity is not known |
| Clerk approves | `PATCH /loans/8` | 403 Forbidden | Identity known, permission missing |
| Replace details | `PUT /loans/8` | 200 OK, or 204 No Content | 204 if no body is returned |
| Maintenance | Any | 503 Service Unavailable | Temporary; `Retry-After` says when to return |

POST is not idempotent, so a repeated submission could create two loans. A unique key sent with the request lets the server detect the repeat.

**Marking points:** five cases with method and code 8 (partial marks) · idempotency remark 2

</details>

## Q3. Suggest a caching policy for a bank website's logo, exchange rates and account statement. Explain how a stale copy is checked.

<details><summary>Answer</summary>

| Content | Header | Reason |
|---|---|---|
| Logo | `Cache-Control: public, max-age=2592000` | Same for everyone, changes rarely |
| Exchange rates | `Cache-Control: public, max-age=60` | Shared, but must be recent |
| Account statement | `Cache-Control: no-store` | Personal and confidential |

**Checking a stale copy:** the server first sends an `ETag` with the file. When the copy expires, the browser sends the value back in `If-None-Match`. If the file is unchanged, the server returns **304 Not Modified** without a body, and the copy is used again. If it has changed, the server returns 200 with the new file and a new `ETag`.

Caching reduces load time, bandwidth and server load, but a wrong policy can show old data or expose private data.

**Marking points:** three policies with reasons 5 · ETag and 304 process 4 · benefit or risk 1

</details>

## Q4. Write HTML and CSS that show four service cards in one column on a phone and four columns on a desktop. Explain each responsive part.

<details><summary>Answer</summary>

```html
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    .services { display: grid; gap: 16px; grid-template-columns: 1fr; }
    @media (min-width: 992px) {
      .services { grid-template-columns: repeat(4, 1fr); }
    }
  </style>
</head>
<body>
  <main class="services">
    <article>Deposit</article>
    <article>Loan</article>
    <article>Card</article>
    <article>Remittance</article>
  </main>
</body>
```

- The **viewport meta tag** makes the phone use its real width instead of a wide virtual page.
- The base rule gives one column. This is the **mobile-first** approach.
- The **media query** changes to four columns when the width is at least 992px.
- `1fr` shares the available width equally, so no fixed sizes are needed.

**Marking points:** viewport tag 2 · base layout 2 · media query 3 · explanation with mobile-first 3

</details>

## Q5. Distinguish XSS from CSRF. For each, explain how it works and give three defences.

<details><summary>Answer</summary>

| | XSS | CSRF |
|---|---|---|
| Idea | Attacker's script runs inside a trusted site | Victim's browser sends an unwanted request to a trusted site |
| Trust abused | The user's trust in the site | The site's trust in the browser |
| Needs | A page that shows input without encoding | A logged-in victim and cookie-based login |
| Can read the response? | Yes | No |

**XSS** works when input is placed in a page as HTML. Defences: encode output for its context, set a Content Security Policy, mark session cookies `HttpOnly`.

**CSRF** works because the browser attaches cookies automatically, even when another site starts the request. Defences: an unpredictable CSRF token in each form, `SameSite` cookies, and asking for the password or an OTP again for important actions.

XSS can defeat CSRF tokens, because a script inside the site can read them. XSS must therefore be fixed first.

**Marking points:** two mechanisms 3 · comparison 2 · defences 4 · relation between them 1

</details>

## Q6. Compare SOAP and REST. Which would you choose for a public exchange-rate service, and which for a legacy interbank system?

<details><summary>Answer</summary>

| | SOAP | REST |
|---|---|---|
| Nature | Protocol | Architectural style |
| Message | XML envelope | Usually JSON |
| Contract | WSDL | Optional OpenAPI document |
| Transport | HTTP, SMTP and others | HTTP in practice |
| Security | TLS and WS-Security at message level | TLS with tokens |
| Caching | Difficult, normally uses POST | GET responses can be cached |

**Public exchange-rate service: REST.** It only reads data, `GET /rates/USD` is easy for any client, and the replies can be cached.

**Legacy interbank system: SOAP.** The strict contract suits formal agreements between organisations. WS-Security can sign the message itself, so protection continues through intermediaries, and existing systems already support it.

**Marking points:** comparison 5 · two justified choices 4 · clear conclusion 1

</details>
