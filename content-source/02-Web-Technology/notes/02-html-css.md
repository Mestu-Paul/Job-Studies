# 2. HTML, CSS and Responsive Design

## Structure and semantic elements

### What happens

**HTML** describes the structure of a page. A page could be built entirely from `<div>`, but `<div>` says nothing about its content. **Semantic elements** state the role of each part, which helps screen readers, search engines and developers.

```html
<body>
  <header><h1>City Bank Branches</h1><nav>...</nav></header>
  <main>
    <section>
      <h2>Notices</h2>
      <article><h3>Eid holiday hours</h3><p>...</p></article>
      <article><h3>New ATM opened</h3><p>...</p></article>
    </section>
    <aside>Exchange rates</aside>
  </main>
  <footer>Contact and copyright</footer>
</body>
```

Each notice makes sense on its own and could be published elsewhere, so it is an `<article>`. The notices belong to one theme, so they are grouped in a `<section>`.

### Key points

- `<header>`: introduction to a page or section. `<footer>`: closing information. Both may appear more than once.
- `<section>`: a thematic group, normally with a heading. `<article>`: complete by itself.
- `<main>`: the main content, used once. `<nav>`: main links. `<aside>`: related side content.
- `<div>` is block level and `<span>` is inline. Neither has meaning.
- `<head>` holds information about the page; `<body>` holds what is shown.
- Void elements have no closing tag: `<br>`, `<hr>`, `<img>`, `<input>`, `<meta>`, `<link>`.

## Forms

### What happens

```html
<form action="/register" method="post" enctype="multipart/form-data">
  <label for="nid">NID</label>
  <input id="nid" name="nid" required pattern="[0-9]{10}">
  <input type="file" name="photo">
  <button type="submit">Send</button>
</form>
```

On submit, the browser checks `required` and `pattern`, then sends each value under its `name`. A field without a `name` is not sent. The `enctype` shown is needed for file upload.

### Key points

- `action` = where to send; `method` = how to send.
- `id` is for labels, CSS and JavaScript; `name` is the key the server receives.
- Browser checks can be bypassed, so the server must validate again.

## CSS: selectors and the cascade

### What happens

**CSS** controls appearance. When several rules set the same property on one element, the browser must choose. It compares importance first, then **specificity**, and finally order, where the later rule wins.

Specificity is counted as (ids, classes, elements):

- `p` is (0,0,1)
- `.note` is (0,1,0)
- `#top .note p` is (1,1,1)

The numbers are compared from the left, so one id beats any number of classes.

### Key points

- `.x` selects a class, `#x` an id, `a b` any descendant, `a > b` a direct child, `a:hover` a state.
- Three ways to add CSS: inline, internal (`<style>`), external (`<link>`). External is best for reuse and caching.
- Inline style beats id, class and element selectors. `!important` beats a normal inline style.

## Box model

### What happens

Every element is a box: content, then padding, then border, then margin.

```css
.card { width: 200px; padding: 10px; border: 5px solid; margin: 20px; }
```

By default `width` means the content only. The visible width is 200 + 2 × 10 + 2 × 5 = **230px**. The margin adds space outside: 230 + 2 × 20 = 270px in total.

With `box-sizing: border-box`, `width` includes padding and border. The visible width is then 200px and the content shrinks to 170px.

### Key points

- `display: none` removes the element from the layout. `visibility: hidden` hides it but keeps its space.
- **Flexbox** arranges items in one dimension; **Grid** in two.
- Position: `static` (default), `relative`, `absolute`, `fixed`, `sticky`.

## Responsive design

### What happens

Without instructions, a phone browser pretends its screen is about 980px wide and shrinks the whole page, so the text is tiny. The **viewport meta tag** tells it to use the real device width:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

A **media query** then applies rules only when a condition is true:

```css
.rates { display: grid; grid-template-columns: 1fr; }

@media (min-width: 768px) {
  .rates { grid-template-columns: 1fr 1fr 1fr; }
}
```

The base rule gives one column for phones, and wider screens get three. Writing the small-screen rules first and adding to them with `min-width` is called **mobile-first**. Phones then process only the simple rules, and the most important content is decided first.

### Key points

- Without the viewport tag, phones do not match the small-screen media queries as expected.
- Mobile-first uses `min-width`; desktop-first uses `max-width`.
- Flexible images: `max-width: 100%`. Relative units: `%`, `rem`, `vw`.
- Responsive design = one page that adapts. Adaptive design = separate fixed layouts for chosen sizes.
