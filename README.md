# 📘 Python Zip Function Example

## 🔹 Description

This program demonstrates the use of the built-in `zip()` function in Python to combine two lists into a list of tuples.

---

## 🔹 Code

```python
l1 = [1,2,3,4,5,6,6]
l2 = ["a","b","c","d","e","f","g"]

d = list(zip(l1, l2))

print("tuple in the list:- ", d)
```

---

## 🔹 Explanation

* `l1` → List of numbers
* `l2` → List of characters

### 👉 `zip(l1, l2)`

* Combines elements from both lists **index-wise**
* Returns an iterator of tuples

### 👉 `list(zip(l1, l2))`

* Converts the zipped result into a list

---

## 🔹 Output

```
tuple in the list:-  [(1, 'a'), (2, 'b'), (3, 'c'), (4, 'd'), (5, 'e'), (6, 'f'), (6, 'g')]
```

---

## 🔹 Important Notes

* `zip()` stops when the **shortest list ends**
* If both lists are equal in length → all elements are paired
* Duplicate values (like `6` in `l1`) are treated normally

---

## 🔹 Expected Output Clarification

If you want output like:

```
[(1,"a"), (1,"b"), (2,"a"), (2,"a")]
```

👉 That is **NOT possible using `zip()`**
👉 That requires **nested loops or list comprehension**

Example:

```python
op = [(i, j) for i in l1[:2] for j in l2[:2]]
print(op)
```

---

## 🔹 Conclusion

* `zip()` is useful for pairing elements from multiple lists
* Best for **parallel iteration**
* Not suitable for **all possible combinations**

---
