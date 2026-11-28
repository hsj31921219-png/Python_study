[🇰🇷 한국어](README.md) | **🇺🇸 English**

# Python 공부 (Python Study)

> Python final exam prep · Day 1 (2026-11-28) · Lessons 1–4
> Goal: finish Python by 2026-12-07. The exam follows the same style (write the code yourself) and difficulty as the professor's practice problems.

## Lesson 1: Printing to the screen (print)

```python
print("Hello")    # Hello
print(3 + 4)      # 7      ← no quotes: Python calculates
print("3 + 4")    # 3 + 4  ← quotes: printed exactly as written
```

- **Anything inside quotes is printed as-is.** Python does not calculate it or look inside any variable.
- How to run: click the ▷ button at the top right of VS Code. The result appears in the Terminal panel at the bottom.

## Lesson 2: Variables (giving a value a name)

A variable is like a contact in your phone. Once you save a number under the name "Mom", you just tap "Mom" and the number comes up.

```python
x = 4
y = 6
x = 1          # saving a new value throws away the old one (4)
print(x + y)   # 7
print("x")     # x   ← quotes: the letter x
print(x)       # 1   ← no quotes: the value stored in x
```

- A single `=` does not mean "equals". It means **store the value on the right under the name on the left**.
- Python reads **one line at a time, from top to bottom**.
- Naming rules: lowercase English, join two words with an underscore (`license_type`), never start with a number, no spaces.

## Lesson 3: Keyboard input (input)

```python
a = int(input("First number: "))
b = int(input("Second number: "))
print(a + b)
```

- `input()` **always returns text**. Wrap it in `int( )` to use it as a number.
- **Close every bracket you open.** `int(input("..."))` ends with `))`.
- (Extra) Reading two values on one line: `a, b = input().split()` cuts the text at the space into two pieces. Reading them on two lines is safer in the exam.

## Lesson 4: Conditions (if / elif / else)

Comparisons: `>` greater, `<` less, `>=` at least, `<=` at most, `==` equal (**two `=` signs!**)

```python
score = int(input("Score: "))
if score >= 90:
    print("A")
elif score >= 80:     # otherwise, is it at least 80?
    print("B")
else:                 # none of the above
    print("C")
```

- Put a **colon `:`** at the end of each condition and **indent** the lines that belong to it (Tab).
- Python checks from the top and runs **only the first match**.
- `A or B`: true if at least one is true. `A and B`: true only if both are true.
- Average: `avg = (a + b + c) / 3` ← the brackets are required, because division happens before addition.
- Nested if (an if inside an if): an `else` pairs with **the if it lines up with**.

## Professor's problems I solved today (condition practice)

### Admission fee (practice 2)
Ages 0–6 free, 7–17 ₩10,000, 18–64 ₩20,000, 65 and over free.
Code: [day01/admission_fee.py](day01/admission_fee.py)

```python
age = int(input("Enter your age: "))

if age >= 18:
    if age >= 65:
        print("Free")
    else:
        print("20,000 won")
elif age >= 7:
    print("10,000 won")
else:
    print("Free")
```

### Driver's license (practice 3)
Assumed criteria: class 1 passes at 70+, class 2 passes at 60+. Any other class gets a message.
Code: [day01/driver_license.py](day01/driver_license.py)

```python
kind = int(input("Enter class 1 or 2: "))

if kind == 1:
    score = int(input("Enter score: "))
    if score >= 70:
        print("Pass")
    else:
        print("Fail")
elif kind == 2:
    score = int(input("Enter score: "))
    if score >= 60:
        print("Pass")
    else:
        print("Fail")
else:
    print("Please enter 1 or 2 only")
```

- Name each real case (class 1, class 2) with `if`/`elif`, and keep `else` for unexpected input.
- Asking for the score inside the `if` means entering 3 shows the message straight away, without asking for a score.

### Three subjects (practice 4)
Pass if the average is 60 or more. But if any one subject is below 40, it is a fail.
Code: [day01/three_subjects.py](day01/three_subjects.py)

```python
a = int(input("Subject 1: "))
b = int(input("Subject 2: "))
c = int(input("Subject 3: "))

if a < 40 or b < 40 or c < 40:
    print("Fail")
else:
    avg = (a + b + c) / 3
    if avg >= 60:
        print("Pass")
    else:
        print("Fail")
```

- **The "but if…" rule overrides the others, so check it first.**
- Test with both passing and failing examples: (50, 50, 50) → Fail, (70, 80, 90) → Pass, (90, 35, 100) → Fail.

## Mistakes I made today / things to watch

1. `print("x")` prints the letter **x**, not the value stored in x.
2. Matching brackets: `int(input("..."))` ends with `))`.
3. Typo `int*input` → `int(input`. `*` means multiply.
4. Equal is `==`, store is `=`. (Writing `avg == ...` causes a NameError.)
5. **`NameError: name '...' is not defined`** means the variable was used before it was created. Check the order of the lines.
6. When copying numbers from the problem (70 points, 60 points…) into the code, double-check they did not get swapped.
7. Go through every condition in the problem one by one. (I caught the missing "65 and over is free" case myself 👍)

## Schedule
- 11/29: Lesson 5 while (up/down game), Lesson 6 lists, Lesson 7 sets
- 11/30: Lesson 8 for, Lesson 9 random and functions (rock-paper-scissors variant, number baseball), Lesson 10 2D lists (8 Queens)
- 12/1: Lesson 11 blackjack review, Lesson 12 exceptions and files
- 12/2–12/5: re-solve problems without looking at answers · 12/6: mock exam · 12/7: review mistakes, done
- Remaining condition problem: gender from a Korean resident registration number (practice 1), in Lesson 6
