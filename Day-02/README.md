# Day 2 · Variables and Data Types

On [Day 1](../Day-01/) you used `print()` to display a message. Today you’ll give a value a name, use that name again, and read six kinds of Python values one piece at a time.

## 1. Read your first assignment

```python
name = "John"
```

Read this as “Give the value `"John"` the name `name`.”

| Piece | What it means |
| --- | --- |
| `name` | The **variable**. Think of it as a label you can use to find the value later. |
| `=` | The **assignment** symbol. Python works out the value on the right and gives it the name on the left. |
| `"John"` | The **value**. The quotes tell Python this is text. A piece of text is called a **string**, or `str` for short. |

An assignment by itself displays nothing when you run a Python file. To see the value, use `print()`. The parentheses hold what you want to display.

```python
name = "John"
print(name)
print("name")
```

```text
John
name
```

On the second line, Python looks up the variable `name` and displays its value. On the third line, the quotes tell Python to display the text `name`. The quotes mark the start and end of the text in your code. They stay off the screen when you print a single string.

## 2. Recognize text and numbers

```python
age = 30
height = 6.1
```

Read `age = 30` as “Give the value `30` the name `age`.” The value is an **integer** (`int`), a whole number. Read `height = 6.1` the same way. The name is `height` and the value is `6.1`, a **float**. A float can represent a number with a decimal part. Even `30.0` is a float because of how it’s written.

A **data type** is the kind of value Python is working with.

| Code | Type | How you can tell |
| --- | --- | --- |
| `30` | Integer (`int`) | A whole number written without quotes or a decimal point. |
| `6.1` | Float (`float`) | A number written with a decimal point. |
| `"30"` or `"6.1"` | String (`str`) | The quotes make the characters inside them text, even when those characters are digits. |

You can use a variable in a calculation. In `age + 1`, Python looks up `age` and adds `1` to its value. To keep the result under the same name, assign it back to `age`.

```python
age = 30
print(age + 1)
print(age)

age = age + 1
print(age)
```

```text
31
30
31
```

Read `age = age + 1` from the right side first. Python looks up the current value (`30`), adds `1`, then gives the result (`31`) the name `age`. Giving an existing variable a new value is called **reassignment**.

## 3. Read and change a list

```python
fruits = ["apple", "banana", "cherry"]
```

`fruits` is the variable. The whole value on the right, including the square brackets `[]`, is a **list**. A list holds items in order. The commas separate the items, and the quotes mark each fruit as a string.

To read one item, write the list’s name followed by square brackets with the item’s position inside. That position is called an **index**. Python starts counting at zero.

| Code | Position | Value |
| --- | --- | --- |
| `fruits[0]` | First | `"apple"` |
| `fruits[1]` | Second | `"banana"` |
| `fruits[2]` | Third | `"cherry"` |

You can replace an item by putting its position on the left side of `=`. Read `fruits[1] = "mango"` as “Put `"mango"` in the second slot.”

```python
fruits = ["apple", "banana", "cherry"]
print(fruits[0])
print(fruits[1])

fruits[1] = "mango"
print(fruits)
```

```text
apple
banana
['apple', 'mango', 'cherry']
```

When you print the whole list, Python shows the brackets and quotes so you can see where each item starts and ends. Here Python uses single quotes to show the strings. Single or double quotes can both mark text in your code.

## 4. Read a tuple

```python
point = (3, 4)
```

`point` is the variable. The value `(3, 4)` is a **tuple**. The comma separates two items, and the parentheses group them together. You could use this tuple to hold two coordinates for a point on a map.

Tuples keep their items in order and count positions from zero just like lists. Use square brackets to read an item, even though you used parentheses to write the tuple.

```python
point = (3, 4)
print(point[0])
print(point[1])

point = (7, 4)
print(point[0])
```

```text
3
4
7
```

A tuple’s slots are fixed. Python calls this **immutable**. Trying to replace one slot with `point[0] = 7` raises a `TypeError`, which is Python telling you this kind of value does not support that operation. Assigning `point = (7, 4)` works because the name now refers to a whole new tuple.

## 5. Read and change a dictionary

```python
person = {"name": "Alice", "age": 25}
```

`person` is the variable. The value in curly braces `{}` is a **dictionary** (`dict`). Think of it as a contact card with labeled fields. Each label is a **key**, and each key has a **value**.

| Code | Key | Value |
| --- | --- | --- |
| `"name": "Alice"` | `"name"` | `"Alice"`, a string |
| `"age": 25` | `"age"` | `25`, an integer |

The colon `:` connects each key to its value. The comma separates the two pairs. To look up a value, put its key inside square brackets. Read `person["age"]` as “Get the value under the key `"age"`.”

```python
person = {"name": "Alice", "age": 25}
print(person["name"])
print(person["age"])

person["age"] = 26
print(person["age"])

person["city"] = "Chicago"
print(person["city"])
```

```text
Alice
25
26
Chicago
```

Assigning to `person["age"]` updates a key that already exists. Assigning to `person["city"]` adds a new pair. Keep the quotes when you mean the literal key `"name"`. If `name` is a variable holding `"John"`, then `person[name]` looks for the key `"John"`. Looking up a missing key raises a `KeyError`.

## 6. Check a value’s type

Python gives each value a type. A variable can refer to values of different types at different points in a program. This is called **dynamic typing**.

```python
age = 30
print(type(age))

age = "30"
print(type(age))
```

```text
<class 'int'>
<class 'str'>
```

Read `print(type(age))` from the inside out. First, `type(age)` checks the type of the value that `age` currently refers to. Then `print()` displays that result. The word `class` is part of how Python displays the type. For now, look for `int` or `str` between the quotes.

## 7. See why type matters

```python
print(30 + 1)
print("30" + "1")

age = "25"
print(age + "1")
```

```text
31
301
251
```

With two integers, `+` adds the numbers. With two strings, it joins the text end to end. Joining text is called **concatenation**. In the third example, `age` refers to `"25"`, so Python joins that text with `"1"`. With integers, `25 + 1` would give you `26`.

If you try `"30" + 1`, Python raises a `TypeError`. That operation gives `+` a string and an integer, so Python needs you to decide whether you want to work with text or numbers.

## Put it together

This example starts with a fresh set of values. Read the assignments from top to bottom. Then trace each `print()` call and predict what appears.

```python
name = "John"
age = 30
height = 6.1
fruits = ["apple", "banana", "cherry"]
point = (3, 4)
person = {"name": "Alice", "age": 25}

print(name)
print(age + 1)
print(fruits[0])
print(point[1])
print(person["name"])
```

<details>
<summary>Check the output</summary>

```text
John
31
apple
4
Alice
```

`height` gets a value, and there’s no `print()` call for it. Try adding `print(height)` if you want to see it on the screen.

</details>

## Run the files

The [examples.py](examples.py) file contains the worked examples. The [practice.py](practice.py) file contains the exercises. With Python 3 installed, open the `Day-02` folder in VS Code, then select **Terminal → New Terminal**. Type these commands in the terminal and press Enter after each one.

```powershell
python examples.py
python practice.py
```

On Windows, if `python` is unavailable, try `py -3 examples.py` and `py -3 practice.py`. The practice file has a couple of predictions that already run. Add your own code under the comments, save the file, and run it again to check your work.

## Practice

1. Give `name` your name and `age` your age. Print your name, then print your age next year.
2. In `fruits`, replace `"banana"` with `"mango"`. Print the whole list.
3. Add a `"city"` key to `person`, then print the city.
4. Predict the results of `30 + 1`, `"30" + "1"`, and `age + "1"` when `age = "25"`. Explain why the results differ.
5. In the practice file, check the type of `price`, trace the two `level` values, change the index to print `dog`, store two fixed map coordinates, and create a dictionary for a book title.

<details>
<summary>Check your answers</summary>

```python
# 1. Use your own name and age here.
name = "Sam"
age = 20
print(name)
print(age + 1)

# 2. Banana is in the second slot, at index 1.
fruits = ["apple", "banana", "cherry"]
fruits[1] = "mango"
print(fruits)

# 3. Assigning to a new key adds it to the dictionary.
person = {"name": "Alice", "age": 25}
person["city"] = "Chicago"
print(person["city"])
```

4. The results are `31`, `301`, and `251`. The first expression adds two integers. The other two join strings.
5. `type(price)` reports `float` for `4.0`. The two `level` lines display `2` and then `beginner`. Use `print(pets[0])` to display `dog`. Use `point = (3, 4)` for the fixed coordinates. For the book, write `book = {"title": "The Hobbit"}` and then `print(book["title"])`.

</details>

## Quick reference

| Type | Example | How to read it |
| --- | --- | --- |
| `str` | `"John"` | Text inside quotes. |
| `int` | `30` | A whole number. |
| `float` | `6.1` | A number that can have a decimal part. |
| `list` | `["apple", "banana", "cherry"]` | Ordered items you can replace. Read the first item with `fruits[0]`. |
| `tuple` | `(3, 4)` | Ordered items in fixed slots. Read the first item with `point[0]`. |
| `dict` | `{"name": "Alice", "age": 25}` | Key-value pairs. Read a value using its key, as in `person["name"]`. |
