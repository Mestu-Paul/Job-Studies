# Computer Networks — MCQ Set 04: Application protocols (DHCP, DNS, email, SNMP, HTTP, WebSocket, ICMP, ARP)

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which protocol finds the MAC address that belongs to a known IPv4 address on the local network?
- a) RARP
- b) ARP
- c) ICMP
- d) DHCP

**2.** HTTP status code 403 means:
- a) Not Found
- b) Unauthorized
- c) Forbidden
- d) Bad Gateway

**3.** What is the correct order of DHCP messages when a client first obtains an address?
- a) Discover, Offer, Request, Acknowledge
- b) Request, Offer, Discover, Acknowledge
- c) Discover, Request, Offer, Acknowledge
- d) Offer, Discover, Request, Acknowledge

**4.** A new client with no IP address sends DHCPDISCOVER. How is it sent?
- a) Unicast to the DHCP server's IP address
- b) Multicast to 224.0.0.9
- c) Unicast to the default gateway
- d) As a broadcast from source 0.0.0.0 to 255.255.255.255

**5.** A user can successfully `ping 8.8.8.8`, but the browser shows "server not found" for every website. What is the most likely problem?
- a) A faulty network cable
- b) DNS name resolution
- c) A wrong default gateway
- d) The DHCP server is down

**6.** Which DNS record maps a hostname to an IPv4 address?
- a) A
- b) AAAA
- c) PTR
- d) NS

**7.** Which DNS record tells other servers which host accepts email for a domain?
- a) CNAME
- b) TXT
- c) MX
- d) SOA

**8.** A reverse DNS lookup (IP address → hostname) uses which record type?
- a) A
- b) MX
- c) CNAME
- d) PTR

**9.** A CNAME record is:
- a) The mail exchanger of a domain
- b) An alias that points one name to another (canonical) name
- c) A mapping from a name to an IPv6 address
- d) The start-of-authority record of a zone

**10.** An officer reads mail on both a phone and a laptop and wants folders and read/unread status to stay in sync, with the mail kept on the server. Which protocol should the mail clients use?
- a) IMAP
- b) POP3
- c) SMTP
- d) SNMP

**11.** Which protocol pushes outgoing mail from a client to its mail server and between mail servers?
- a) POP3
- b) IMAP
- c) MIME
- d) SMTP

**12.** A switch notices a link going down and immediately sends an unsolicited SNMP message to the management station. This message is a:
- a) Get
- b) Set
- c) Trap
- d) GetNext

**13.** The structured collection of objects an SNMP agent exposes, each identified by an OID, is called the:
- a) MIB
- b) DIT
- c) RIB
- d) ARP cache

**14.** Which SNMP version provides authentication and encryption instead of plaintext community strings?
- a) SNMPv1
- b) SNMPv3
- c) SNMPv2c
- d) RMON

**15.** Which HTTP method is idempotent and replaces the entire resource at a given URI?
- a) POST
- b) PUT
- c) PATCH
- d) CONNECT

**16.** Which HTTP method returns only the response headers, without a body?
- a) GET
- b) OPTIONS
- c) TRACE
- d) HEAD

**17.** Which HTTP method is NOT idempotent?
- a) GET
- b) PUT
- c) POST
- d) DELETE

**18.** A browser-based trading dashboard must receive price updates pushed by the server and send orders back over the same long-lived, low-overhead connection. Which technology fits best?
- a) WebSocket
- b) HTTP/1.0 with a new request every second
- c) FTP
- d) SMTP

**19.** What status code does a server return when it accepts a WebSocket upgrade request?
- a) 200 OK
- b) 301 Moved Permanently
- c) 101 Switching Protocols
- d) 204 No Content

**20.** `ping` sends ICMP type ___ and expects ICMP type ___ in reply.
- a) 0, 8
- b) 3, 11
- c) 11, 3
- d) 8, 0

**21.** ICMP Type 3, Code 3 means:
- a) Destination port unreachable
- b) Destination network unreachable
- c) TTL exceeded in transit
- d) Echo reply

**22.** traceroute discovers each hop because intermediate routers send back which ICMP message?
- a) Echo Reply
- b) Time Exceeded (Type 11)
- c) Redirect (Type 5)
- d) Parameter Problem (Type 12)

**23.** An ARP request and its ARP reply are normally sent as:
- a) Both unicast
- b) Both broadcast
- c) Request broadcast, reply unicast
- d) Request unicast, reply broadcast

**24.** A diskless workstation knows its own MAC address and needs to learn its IP address at boot. Which legacy protocol was designed for exactly this?
- a) ARP
- b) ICMP
- c) DNS
- d) RARP

**25.** A host sends a gratuitous ARP when its interface comes up. What is the main purpose?
- a) Announce its own IP–MAC mapping and detect a duplicate IP address
- b) Request an IP address from DHCP
- c) Find the default gateway's IP address
- d) Resolve a hostname to an IP address

**26.** A reverse proxy forwards a request to the upstream application server and receives an invalid response from it. Which status code does the proxy return to the client?
- a) 500 Internal Server Error
- b) 502 Bad Gateway
- c) 404 Not Found
- d) 301 Moved Permanently

**27.** HTTP status code 401 means:
- a) The server crashed
- b) The resource has moved
- c) Access is refused even with a valid login
- d) Authentication is required or the credentials supplied are invalid

**28.** HTTP is stateless. Which mechanism is most commonly used to keep a user logged in across many requests?
- a) ICMP messages
- b) TTL values
- c) Cookies or session tokens
- d) The ARP cache

**29.** The DHCP server is on 10.1.1.0/24 and the clients are on 10.2.2.0/24, with a router between them. What must be configured on the router's interface facing the clients?
- a) A DHCP relay agent (for example `ip helper-address`)
- b) NAT overload
- c) Spanning Tree Protocol
- d) Port security

**30.** DNS normally uses UDP 53. In which case does it use TCP 53?
- a) Ordinary A-record lookups
- b) Ping requests
- c) Every reverse lookup
- d) Zone transfers between DNS servers (and responses too large for UDP)

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | ARP: IP → MAC. RARP is the reverse. |
| 2 | c | 403 = authenticated but not allowed. 401 = not authenticated. |
| 3 | a | DORA: Discover → Offer → Request → Acknowledge. |
| 4 | d | The client has no address yet and doesn't know the server, so it broadcasts from 0.0.0.0 (UDP 68 → 67). |
| 5 | b | Reaching a public IP proves cabling, gateway and routing work; failing only by name points to DNS. A DHCP failure would give APIPA and no internet at all. |
| 6 | a | A = IPv4; AAAA = IPv6; PTR = reverse; NS = name server. |
| 7 | c | MX = mail exchanger (with priority). |
| 8 | d | PTR records live under in-addr.arpa for reverse lookups. |
| 9 | b | CNAME = canonical name (alias), e.g. www → web01. |
| 10 | a | IMAP keeps mail on the server and syncs state across devices; POP3 usually downloads and deletes. |
| 11 | d | SMTP is the push protocol; POP3/IMAP pull; MIME is a message format, not a transfer protocol. |
| 12 | c | Trap = unsolicited agent → manager alert (UDP 162). |
| 13 | a | Management Information Base. (RIB = routing table, DIT = LDAP directory tree.) |
| 14 | b | SNMPv3 adds the User-based Security Model: authentication + privacy (encryption). v1/v2c use plaintext community strings. |
| 15 | b | PUT replaces the full resource and repeating it gives the same result. PATCH is a partial update. |
| 16 | d | HEAD = GET without the body. |
| 17 | c | Repeating a POST can create duplicate resources/orders. GET, PUT and DELETE are idempotent. |
| 18 | a | WebSocket gives a persistent full-duplex channel over one TCP connection; the server can push any time. |
| 19 | c | Upgrade handshake succeeds with 101 Switching Protocols. |
| 20 | d | Echo Request = type 8; Echo Reply = type 0. |
| 21 | a | Type 3 = destination unreachable; code 3 = port unreachable (code 0 network, 1 host). |
| 22 | b | Each router that decrements TTL to 0 drops the probe and returns Time Exceeded (type 11). |
| 23 | c | The requester doesn't know the target's MAC, so it broadcasts; the owner replies directly (unicast). |
| 24 | d | RARP: MAC → IP, for diskless stations; later replaced by BOOTP and DHCP. |
| 25 | a | Gratuitous ARP announces the host's own mapping, updates neighbours' caches and reveals duplicate IPs. |
| 26 | b | 502 = the gateway/proxy got an invalid response from upstream. 504 would be no response in time. |
| 27 | d | 401 Unauthorized really means "unauthenticated". (c) describes 403. |
| 28 | c | Cookies / session IDs / tokens carry state between otherwise independent HTTP requests. |
| 29 | a | DHCP Discover is a broadcast, which routers don't forward; a relay agent converts it to unicast to the server. |
| 30 | d | Zone transfers (AXFR/IXFR) and oversized responses use TCP; normal queries use UDP. |

</details>
