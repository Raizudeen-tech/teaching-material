<Phase 8: Binary Search>
Welcome to Phase 8! Binary Search is a shockingly powerful algorithm. It allows you to search through millions of items in a fraction of a second. If there is one algorithm you must master completely, it is Binary Search.

---

## 🎯 What You'll Learn
- The power of O(log n) time complexity.
- Classic binary search template.
- How to avoid common pitfalls (infinite loops, off-by-one errors).
- Advanced binary search: finding boundaries (leftmost/rightmost).
- Searching in rotated arrays.
- Binary search on answer (search space reduction).

---

## 📚 Key Concepts

### 1. Why Binary Search is Important
> 💡 **Analogy:** Imagine looking for "Mango" in a 1000-page dictionary. You wouldn't check page 1, page 2, page 3... You'd open it roughly in the middle. If you see words starting with "M", you're close! If you see words starting with "S", you know "Mango" must be in the earlier half. You discard half the book in one step!

In O(log n) time, if `n` is 1,000,000, it only takes ~20 steps to find your item. 

### 2. Classic Binary Search on Sorted Array
The standard approach involves maintaining a `left` and `right` pointer. You find the `mid`, check if it's your target. If not, you shrink the search space by half.

### 3. Common Pitfalls
1. **Integer Overflow for Mid:** Use `mid = left + (right - left) // 2` instead of `(left + right) // 2` to prevent overflow in languages like Java/C++ (Python handles arbitrarily large integers, so `(left+right)//2` is fine, but it's good practice).
2. **Infinite Loops:** This happens if `left <= right` is used but `left` or `right` are incorrectly updated (e.g., `left = mid` instead of `left = mid + 1`).

### 4. Templates: Find Exact, Find Leftmost, Find Rightmost
- **Find Exact:** Look for a target. If found, return index. Stop when `left > right`.
- **Find Leftmost (First Occurrence):** If target is found, don't stop! Keep searching in the left half to see if there's an earlier occurrence.
- **Find Rightmost (Last Occurrence):** If target is found, keep searching in the right half.

### 5. Binary Search on Answer
This is a powerful pattern. Sometimes the array isn't given, but you are asked to find the minimum/maximum valid answer. If the problem space is monotonic (e.g., if X works, everything > X also works), you can binary search the answer!
> 💡 **Analogy:** You need to find the minimum speed to reach an office on time. If 50 km/h is fast enough, then 60 km/h is definitely fast enough. If 30 km/h is too slow, 20 km/h is definitely too slow. This monotonicity allows binary search!

### 6. Binary Search on Rotated Arrays
When a sorted array is rotated (e.g., `[4,5,6,7,0,1,2]`), one half is ALWAYS strictly sorted. You can determine which half is sorted by comparing `mid` with `left` or `right`, and check if your target lies in that sorted half.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| **Monotonicity** | A property where a sequence is consistently non-increasing or non-decreasing. |
| **Search Space** | The range of possible answers you are considering at any step. |
| **Midpoint** | The middle index evaluated at each step. |

---

## 💡 Practice Tips
1. Array is sorted? Think Binary Search.
2. Asked for O(log n) time? Think Binary Search.
3. The tricky part of Binary Search is almost always the `while` condition (`<` vs `<=`) and the updates (`mid - 1` vs `mid`). Pick ONE template and master it.
4. Python's `bisect` module is great for quick binary searching in competitive programming.

---

## 📝 What's Next?
- [ ] Master the classic template
- [ ] Solve boundary-finding (first/last position)
- [ ] Understand rotated sorted arrays
- [ ] Solve "Binary search on answer" problems (like Koko eating bananas)
