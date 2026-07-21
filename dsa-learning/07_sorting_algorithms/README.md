<Phase 7: Sorting Algorithms>
Welcome to Phase 7! Sorting is one of the most fundamental operations in computer science. Whether you're organizing a list of names, finding the median of a dataset, or optimizing a search algorithm, sorting is often the crucial first step.

---

## 🎯 What You'll Learn
- Understand fundamental sorting algorithms and their mechanics.
- Analyze the time and space complexity of various approaches.
- Grasp advanced divide-and-conquer sorting techniques like Merge Sort and Quick Sort.
- Learn about the concept of "stability" in sorting.
- Know when to write your own sort and when to use Python's built-in functions.

---

## 📚 Key Concepts

### 1. Why Sorting Matters
> 💡 **Analogy:** Imagine trying to find a specific word in a dictionary where the words are placed in random order. It would take forever! But because a dictionary is sorted alphabetically, you can find any word in seconds using a smart search strategy (like Binary Search, which we'll cover next).

Sorting prepares data for efficient searching, simplifies identifying duplicates, and makes it easy to find extreme values (like the top 10 highest scores).

### 2. Bubble Sort
Bubble sort repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order. 
> 💡 **Analogy:** Think of bubbles rising to the surface of a pond. The largest elements "bubble" up to their correct position at the end of the list one by one.

### 3. Selection Sort
Selection sort divides the input list into two parts: a sorted sublist and an unsorted sublist. It repeatedly selects the smallest element from the unsorted sublist and moves it to the end of the sorted sublist.
> 💡 **Analogy:** Imagine you have a hand of playing cards. You look through all the cards, find the smallest one, and place it in a new sorted pile. You repeat this until you have no cards left in your hand.

### 4. Insertion Sort
Insertion sort builds the final sorted array one item at a time. It takes each element from the unsorted portion and inserts it into its correct position in the sorted portion.
> 💡 **Analogy:** This is exactly how most people sort a hand of playing cards. You take a card, look at the ones you've already sorted, and insert the new card right where it belongs.

### 5. Merge Sort
Merge Sort is a "Divide and Conquer" algorithm. It divides the input array into two halves, recursively sorts them, and then merges the two sorted halves.
> 💡 **Analogy:** Suppose Rahul and Priya each have a sorted stack of exam papers. To combine them into one large sorted stack, they just compare the top paper of each stack and take the smaller one, repeating until both stacks are empty.

### 6. Quick Sort
Quick Sort is another "Divide and Conquer" algorithm. It picks an element as a "pivot" and partitions the given array around the picked pivot.
> 💡 **Analogy:** You want to sort students by height. You pick one student (the pivot). You tell everyone shorter to stand on the left, and everyone taller on the right. Then you repeat this process for the left and right groups.

### 7. Counting Sort and Radix Sort
These are non-comparison-based sorting algorithms.
- **Counting Sort:** Counts the occurrences of each unique element. Great when the range of possible values is small.
- **Radix Sort:** Sorts numbers digit by digit, starting from the least significant digit to the most significant digit.

### 8. Python's Built-in Sort (Timsort)
Python uses Timsort, a hybrid sorting algorithm derived from merge sort and insertion sort. It is highly optimized for real-world data, which often contains partially sorted sequences. In most practical scenarios, you should just use Python's `list.sort()` or `sorted()`.

### 9. Stability in Sorting
A sorting algorithm is **stable** if two objects with equal keys appear in the same order in sorted output as they appear in the input array.
> 💡 **Analogy:** If you sort a list of students by age, and two students (Rahul and Priya) are both 20 years old, a stable sort guarantees that if Rahul was listed before Priya originally, he will still be listed before her in the sorted result.

---

## 🧠 Key Terminology
| Term | Definition |
|------|-----------|
| **In-place Sort** | A sort that requires only O(1) extra memory space. |
| **Stable Sort** | A sort that preserves the relative order of equal elements. |
| **Pivot** | The element chosen in Quick Sort to partition the array. |
| **Divide and Conquer** | Breaking a problem down into smaller sub-problems, solving them recursively, and combining the results. |

## 📊 Comparison Table

| Algorithm | Best Time | Avg Time | Worst Time | Space | Stable? | In-place? |
|-----------|-----------|----------|------------|-------|---------|-----------|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | Yes | Yes |
| Selection Sort| O(n²) | O(n²) | O(n²) | O(1) | No | Yes |
| Insertion Sort| O(n) | O(n²) | O(n²) | O(1) | Yes | Yes |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes | No |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | No | Yes |
| Timsort | O(n) | O(n log n) | O(n log n) | O(n) | Yes | No |

---

## 💡 Practice Tips
1. Whenever you see a problem asking to find duplicate, missing, or k-th elements, think if sorting helps.
2. In interviews, if you are asked to sort in better than O(n log n), look into Counting Sort (array elements are bounded in a small range).
3. Be comfortable implementing Merge Sort and Quick Sort from scratch.
4. Master custom comparators using Python's `key` parameter.

---

## 📝 What's Next?
- [ ] Understand the O(n²) sorts (Bubble, Selection, Insertion)
- [ ] Implement Merge Sort and Quick Sort
- [ ] Master Python's `sorted()` with custom keys
- [ ] Solve interval and custom sorting LeetCode problems
