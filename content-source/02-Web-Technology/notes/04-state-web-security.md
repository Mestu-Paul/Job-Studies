# 4. Cookies, Sessions, Tokens and Web Security

## Remembering the user

### What happens

HTTP is stateless, so after login the server needs a way to recognise the next request.

With a **session**, the server creates a record of the user and gives it a long random ID. It sends the ID in a cookie. The browser returns that cookie with every request, and the server looks up the record. The data stays on the server; the browser holds only the ID.

With a **token** such as a **JWT**, the server puts the user's details in the token and signs it. It does not need to store a record, because it can check the signature. The drawback is that a token cannot easily be cancelled before it expires.

### Key points

- **Cookie:** small text stored by the browser, about 4 KB, sent automatically to its site.
- Session cookie: deleted when the browser closes. Persistent cookie: has an expiry date.
- JWT = header.payload.signature. It is **signed, not encrypted**, so anyone can read the payload.
- `localStorage` stays until cleared, `sessionStorage` until the tab closes. Neither is sent automatically.

## Cookie risks and protection

### Key points

| Risk | What the attacker does | Protection |
|---|---|---|
| Theft by script | Reads the cookie through XSS | `HttpOnly` |
| Theft on the network | Listens to plain HTTP | `Secure`, HTTPS everywhere |
| Forged request (CSRF) | Makes the browser send the cookie | `SameSite`, CSRF token |
| Session fixation | Makes the victim use a known session ID | New session ID after login |
| Tracking | Follows users across sites with third-party cookies | Blocking them, user consent |

## Cross-site scripting (XSS)

### What happens

XSS happens when a site puts untrusted input into a page as code. Suppose a branch feedback page shows comments with `box.innerHTML = comment`. A comment containing an HTML tag with a script handler becomes part of the page, and the script runs in the browser of everyone who reads it. It runs with the site's own rights, so it can act as the logged-in user.

If the page used `box.textContent = comment`, the same input would appear as harmless text.

### Key points

- **Stored:** saved in the database and shown to others. **Reflected:** comes back at once from the request, usually through a link. **DOM-based:** page JavaScript itself inserts the input.
- A `<script>` tag inserted through `innerHTML` does not run, but event attributes such as `onerror` do. Blocking only the word "script" is therefore not enough.
- Prevention: **encode output**, validate input, use `textContent`, set a **Content Security Policy**, mark cookies `HttpOnly`.

## CSRF and SQL injection

### What happens

In **CSRF**, a user is logged in to a bank and opens a malicious page in another tab. That page submits a hidden form to the bank. The browser attaches the bank's cookie, so the request looks genuine. A **CSRF token** stops this: the bank puts a random value in its own forms, and the attacker's page cannot read it.

In **SQL injection**, input becomes part of a query. With `"SELECT * FROM users WHERE name = '" + input + "'"`, the input `' OR '1'='1` makes the condition always true. A **parameterised query** sends the input separately, so it is only ever treated as a value.

### Key points

- XSS abuses the **user's trust in the site**. CSRF abuses the **site's trust in the browser**.
- SQL injection prevention: parameterised queries first, then input validation and a database account with few rights.

## Same-origin policy, CORS and frames

### What happens

An **origin** is scheme + host + port. The **same-origin policy** stops a script from one origin reading data from another. Otherwise any site you visit could read your mail in another tab.

Sometimes sharing is wanted. With **CORS**, a server lists the origins allowed to read its responses, in the `Access-Control-Allow-Origin` header. For requests that may change data, the browser first sends an OPTIONS request called a **preflight**.

Pages can also contain other pages in an `<iframe>`. A script may not read a frame from another origin, but it may be allowed to **navigate** it, meaning load a new address in it. Browsers use the **descendant policy**: a frame may navigate the frames nested inside it. The reason is that a page already controls the screen area of the frames within it. It could draw over that area anyway, so replacing the content gives it no new power. Allowing it to navigate an unrelated frame would be dangerous, because it could put a false login form inside a page the user trusts.

**Clickjacking** uses frames differently. The attacker loads a real site in an invisible frame over a fake button, so the user's click lands on the real site.

### Key points

- `https://a.com` and `http://a.com` differ in scheme, so they are different origins. `https://a.com/x` and `https://a.com/y` are the same origin.
- CORS relaxes the same-origin policy. It is not a protection against CSRF.
- Clickjacking defence: `Content-Security-Policy: frame-ancestors` or `X-Frame-Options: DENY`.
