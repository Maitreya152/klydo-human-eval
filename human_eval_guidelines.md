# Human Evaluation Guidelines
## Fashion Search Quality Assessment

## 1. Task Description

### 1.1 What You Are Evaluating

You are evaluating **fashion product search results**. Given a user's search query (e.g., *"floral summer dress"*), two search systems have each returned their top-5 product results. Your job is to:

1. **Pick a winner** — the method that better serves the user's intent — or declare a **Tie**

### 1.2 What You Will See

For each query, you will be shown:

```
User Query: "<search query text>"

── Method A Results ──
1. <Product Name> | Brand: <Brand> | Category: <Category> | Price: <Price>
   [Product Image]

2. <Product Name> | Brand: <Brand> | Category: <Category> | Price: <Price>
   [Product Image]
... (up to 5 results)

── Method B Results ──
1. <Product Name> | Brand: <Brand> | Category: <Category> | Price: <Price>
   [Product Image]
... (up to 5 results)
```

Both the **product image** and the **product metadata** (name, brand, category, price) are available to you. Use both when making your judgment.

### 1.3 What You Are NOT Evaluating

- Do **not** evaluate based on personal taste or brand preference
- Do **not** let the number of results influence your judgment — always evaluate based on the quality of presented results, not quantity

---

## 2. Evaluation Criteria

> **Priority Order:** Visual Relevance is weighted more heavily than Textual Relevance when determining the winner. When in doubt, prioritize visual match.


### 2.1 Visual Relevance

> **Definition:** How well do the **product images** match the **visual intent** of the search query? Consider style, color, shape, silhouette, pattern, and overall aesthetic.

**Examples:**

- Query: *"red wrap dress"* → Results show blue t-shirts → **Not visually relevant**
- Query: *"red wrap dress"* → Results show 3 red wrap dresses, 1 orange midi, 1 red blouse → **Visually relevant**

---

### 2.2 Textual Relevance

> **Definition:** How well do the **product names, categories, and other metadata** (price, brand) align with the search terms in the query?

**Examples:**

- Query: *"kurta under ₹500"* → Results show kurtas priced ₹300–₹480 → **Textually relevant**
- Query: *"kurta under ₹500"* → Results show jeans, sneakers, and sarees → **Not textually relevant**

---

### 2.3 Overall Winner

After considering both criteria for both methods, select your overall winner:

| Choice | When to Use |
|---|---|
| **A** | Method A produces meaningfully better results overall, weighted by visual > textual relevance |
| **B** | Method B produces meaningfully better results overall, weighted by visual > textual relevance |
| **Tie** | Both methods are roughly equivalent in quality |
