Phase 5: Hash Tables
Welcome to the magic of O(1) time complexity! In this phase, we'll dive into Hash Tables, one of the most widely used data structures in computer science. Hash tables are the secret sauce behind Python's dictionaries and sets, allowing us to perform incredibly fast lookups, insertions, and deletions.

---

## 🎯 What You'll Learn
- How hash functions work and why they are essential
- The internal mechanics of hash tables: buckets and collisions
- Collision resolution strategies: Chaining and Open Addressing
- When to use hash maps (dictionaries) vs hash sets
- Common problem-solving patterns: Frequency Counting, Two-Sum, and Grouping

---

## 📚 Key Concepts

### 1. What is Hashing?
Hashing is the process of converting a given key into another value, called a hash code, using a mathematical function known as a **hash function**.

> 💡 **Analogy:** Imagine a library where the librarian (the hash function) takes a book's title (the key) and instantly tells you the exact shelf number (the hash code) where the book belongs. You don't have to search the whole library; you go straight to the shelf!

A good hash function should:
1. Be fast to compute.
2. Distribute keys uniformly across all available buckets.
3. Always return the same output for the same input.

### 2. Hash Table Internals
A hash table uses an array to store elements. The hash code calculated by the hash function is used as an index (often modulated by the array size) to place the element in a specific "bucket" in the array.

### 3. Collision Resolution
What happens if Rahul and Priya both get assigned to shelf number 5? This is called a **collision**.
There are two main ways to handle it:
- **Chaining:** Each bucket holds a linked list (or another collection). If multiple keys hash to the same bucket, we just add them to the list in that bucket.
- **Open Addressing:** If a bucket is full, we look for the next available bucket using a sequence (like linear probing: check bucket+1, then bucket+2, etc.).

### 4. Hash Maps vs Hash Sets
- **Hash Maps (`dict` in Python):** Store Key-Value pairs. Use when you need to map an identifier to some data (e.g., employee ID to employee details).
- **Hash Sets (`set` in Python):** Store unique Keys only. Use when you just need to check if something exists or to remove duplicates.

### 5. Common Patterns
- **Frequency Counting:** Use a hash map to count occurrences of elements.
- **Two-Sum Pattern:** Store elements you've seen so far to find complementary pairs in O(1) time.
- **Grouping:** Group items by a certain characteristic (e.g., anagrams) using a hash map where values are lists.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| **Hash Table** | A data structure that maps keys to values for highly efficient lookup. |
| **Hash Function** | A function that computes an index into an array of buckets, from which the desired value can be found. |
| **Collision** | When two different keys generate the same hash code / index. |
| **Chaining** | A collision resolution technique storing a list of elements in each bucket. |
| **Load Factor** | The ratio of the number of elements to the number of buckets. When this gets high, the table resizes. |

---

## 💡 Practice Tips
1. Whenever you see a problem asking for "frequency", "counts", or "duplicates", think **Hash Map** or **Hash Set**.
2. If you need to search for an element in an array repeatedly, convert it to a `set` first. Lookups will drop from O(N) to O(1).
3. The "Two-Sum" pattern using a hash map to store complements is incredibly versatile and appears in many variations.
4. Python's `collections.Counter` and `collections.defaultdict` are powerful tools for hash map problems.

---

## 📝 What's Next?
- [ ] Implement a basic hash table from scratch to understand the internals.
- [ ] Solve frequency counting and grouping problems.
- [ ] Master the Two-Sum pattern and its variations.
- [ ] Understand when to use sets for fast lookups.
