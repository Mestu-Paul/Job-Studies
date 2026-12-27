# 3. JavaScript, DOM, Validation, AJAX and jQuery

## Language basics

### Key points

- `var` has function scope. `let` and `const` have block scope. `const` cannot be reassigned, but the contents of a `const` object can change.
- `==` converts types before comparing; `===` does not. `5 == "5"` is true and `5 === "5"` is false.
- `+` with a string joins: `"5" + 2` gives `"52"`. `-` converts to numbers: `"5" - 2` gives `3`.
- `typeof null` gives `"object"`, a historical mistake in the language.
- `undefined` = no value was given. `null` = deliberately empty.
- `JSON.parse` turns text into an object. `JSON.stringify` turns an object into text.
- JavaScript normally runs in the browser. **Node.js** runs it on a server.

## Changing the page through the DOM

### What happens

The browser turns HTML into a tree of objects called the **Document Object Model (DOM)**. JavaScript changes the page by changing this tree.

```html
<p id="balance" class="low">Tk 500</p>
<input id="amount" value="100">
<button id="add">Deposit</button>

<script>
  document.getElementById("add").addEventListener("click", function () {
    const amount = Number(document.getElementById("amount").value);
    const p = document.getElementById("balance");
    p.textContent = "Tk " + (500 + amount);
    p.setAttribute("class", "ok");
    p.style.fontWeight = "bold";
  });
</script>
```

Clicking the button changes the text, the class and the style. Only the copy in the browser changes; the file on the server stays the same.

### Key points

- Find: `getElementById`, `getElementsByTagName`, `querySelector`, `querySelectorAll`.
- Text: `textContent` (treated as plain text). Markup: `innerHTML` (parsed as HTML). Form field: `value`. Attribute: `setAttribute`. Style: `element.style`.
- `getElementsByTagName` returns a collection, so one element needs an index such as `[0]`.
- **Bubbling:** an event on a child then reaches its parents. `stopPropagation()` stops this, and `preventDefault()` cancels the browser's default action.

## Client-side validation

### What happens

Checking input in the browser gives an instant message and saves a request.

```html
<form id="f">
  <input id="mobile" placeholder="01XXXXXXXXX">
  <span id="err"></span>
  <button>Save</button>
</form>
<script>
  document.getElementById("f").addEventListener("submit", function (e) {
    const ok = /^01[3-9][0-9]{8}$/.test(document.getElementById("mobile").value.trim());
    document.getElementById("err").textContent = ok ? "" : "Enter a valid 11-digit mobile number";
    if (!ok) e.preventDefault();
  });
</script>
```

In the pattern, `^` and `$` fix the start and end, `[3-9]` allows one digit from 3 to 9, and `{8}` means exactly eight digits.

The same check in **jQuery**:

```javascript
$("#f").on("submit", function (e) {
  const ok = /^01[3-9][0-9]{8}$/.test($("#mobile").val().trim());
  $("#err").text(ok ? "" : "Enter a valid 11-digit mobile number");
  if (!ok) e.preventDefault();
});
```

A simple email pattern is `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`: some characters, an `@`, more characters, a dot, and more characters, with no spaces.

### Key points

- Client-side validation is for convenience. **Server-side validation is for security**, because a user can disable JavaScript or send requests with another tool.

## AJAX

### What happens

Without AJAX, asking the server for anything loads a whole new page. With **AJAX**, JavaScript sends the request in the background and updates only one part. The user can keep working, because the call is **asynchronous**: the code after it continues, and a function runs when the reply arrives.

```javascript
fetch("/api/rates/usd")
  .then(function (res) {
    if (!res.ok) throw new Error("Status " + res.status);
    return res.json();
  })
  .then(function (data) { document.getElementById("usd").textContent = data.rate; })
  .catch(function () { document.getElementById("usd").textContent = "Unavailable"; });
```

`fetch` fails by itself only on a network error. A 404 or 500 still counts as a reply, so `res.ok` must be checked.

### Key points

- AJAX = Asynchronous JavaScript And XML, though JSON is now more common.
- Built on `XMLHttpRequest` or the newer `fetch`.

## jQuery AJAX functions

### What happens

**jQuery** is a JavaScript library with shorter syntax for DOM work and AJAX. Its AJAX functions differ in how much you control.

```javascript
// Full control: any method, headers, timeout, error handling
$.ajax({
  url: "/api/loans/12", method: "PUT", contentType: "application/json",
  data: JSON.stringify({ status: "approved" }), timeout: 5000,
  success: function () { $("#msg").text("Saved"); },
  error: function (xhr) { $("#msg").text("Failed: " + xhr.status); }
});

// GET only: you decide what to do with the data
$.get("/api/branches", { city: "Khulna" }, function (list) { $("#count").text(list.length); });

// Fetch HTML and place it inside the selected element
$("#notices").load("/notices.html");
```

### Key points

| | `$.ajax()` | `$.get()` | `$(selector).load()` |
|---|---|---|---|
| Method | Any | GET | GET (POST if data is an object) |
| Called on | `$` | `$` | A selected element |
| Result | Handled by your code | Handled by your code | Inserted into the element |
| Error handling | Built-in option | `.fail()` | Status in the callback |

- `$.get()` and `.load()` are shortcuts built on `$.ajax()`.
