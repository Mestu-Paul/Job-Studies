# 5. Servers, Frameworks, .NET and Web Services

## Web server and application server

### What happens

A request for `logo.png` needs only a file, and a **web server** can return it directly. A request for "my last ten transactions" needs a program that checks the login, queries the database and builds a reply. That program runs in an **application server**.

In a common arrangement, the web server receives everything. It returns static files itself and passes the rest to the application server. In that role it is a **reverse proxy**.

### Key points

| | Web server | Application server |
|---|---|---|
| Main work | Static content, HTTP handling | Business logic, dynamic content |
| Services | TLS, compression, caching | Transactions, connection pooling, messaging |
| Examples | Apache HTTP Server, Nginx, IIS | WildFly, WebLogic, WebSphere |

- Tomcat is a servlet container: it runs Java web applications but lacks some full application server services.
- **Forward proxy** acts for clients. **Reverse proxy** acts for servers.
- **Three-tier architecture:** presentation (browser), logic (application server), data (database).
- Server-side languages: PHP, Java, C#, Python, JavaScript on Node.js.

## MVC

### What happens

A customer opens `/accounts/15`. The **controller** receives the request and checks the input. It asks the **model** for account 15; the model holds the business rules and reads the database. The controller passes the result to the **view**, which produces the HTML. If the design changes, only the view is edited.

### Key points

- Model = data and rules. View = display. Controller = handles the request and connects the two.
- Benefits: separate responsibilities, easier testing, parallel work, several views for one model.

## Why use a framework

### What happens

Every web application needs routing, input checking, database access, login and error handling. Writing these again for each project wastes time and repeats security mistakes. A **framework** supplies them and fixes the project structure.

The difference from a library is who is in charge. Your code calls a library, while a framework calls your code at the right moment. This is **inversion of control**.

### Key points

- Benefits: speed, reuse, standard structure, tested security features, ORM, testing support.
- Costs: learning time, some overhead, dependence on its updates.
- Back end: Django, Flask (Python), Laravel (PHP), Spring Boot (Java), ASP.NET Core (C#), Express (Node.js).
- Front end: Angular (framework), React (library), Vue.
- **ORM** maps database tables to classes, so code works with objects instead of raw SQL.

## .NET

### What happens

A C# program is not compiled straight to machine code. The compiler produces **Intermediate Language (IL)**. When the program runs, the **Common Language Runtime (CLR)** uses its **just-in-time (JIT)** compiler to turn IL into machine code for that computer. VB.NET and F# also compile to IL, so code written in one language can use classes written in another.

### Key points

- **CLR:** runs the code; provides JIT, garbage collection, exception handling, type safety.
- **Class library (FCL/BCL):** ready classes for files, collections, networking, data.
- **CTS** (Common Type System): defines the types all .NET languages share. **CLS** (Common Language Specification): the minimum rules for languages to work together.
- **Managed code** runs under the CLR; unmanaged code does not.
- .NET Framework is Windows only. Modern **.NET** (formerly .NET Core) also runs on Linux and macOS.

### DataReader and DataSet

- **ADO.NET** is the .NET library for database access.
- **DataReader:** reads rows one at a time, forward only and read only, with the connection open. Fast, with low memory use.
- **DataSet:** holds tables in memory and works after the connection is closed. Can be edited, but uses more memory.
- `ExecuteReader` returns rows, `ExecuteNonQuery` returns the number of rows affected, `ExecuteScalar` returns a single value.
- `XmlReader` and `XmlWriter` read and write XML as a forward-only stream.

## Web services

### What happens

A **web service** lets programs, rather than people, use a system over the network. A shop's program asks a bank's service to confirm a payment, and the two may be written in different languages.

**SOAP** is a protocol. Every message is an XML envelope, and a **WSDL** file describes the operations exactly. It has standards for signing and encrypting messages, so it remains in older banking systems.

**REST** is an architectural style. Each resource has a URL such as `/accounts/15`, and the HTTP method states the action. Replies are usually JSON. It is lighter and can use HTTP caching.

### Key points

| | SOAP | REST | GraphQL | gRPC | WebSocket |
|---|---|---|---|---|---|
| Kind | Protocol | Style | Query language | RPC framework | Protocol |
| Format | XML | Usually JSON | JSON | Protocol Buffers | Any |
| Strong point | Formal contract, WS-Security | Simple, cacheable | Client selects fields | Fast between services | Two-way, always open |

- REST constraints: client-server, stateless, cacheable, uniform interface, layered system, code on demand (optional).
- Securing a web service: HTTPS, OAuth 2.0 or tokens, input validation, rate limiting, logging, an API gateway.
- **OAuth 2.0** is for authorization (giving limited access). **OpenID Connect** adds authentication on top.
- VPN questions sometimes appear with web topics; they belong to the networks and security folders.
