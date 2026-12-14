# Working with JSON

## Concept
JSON is a text format for storing and exchanging structured data.

## Real-world analogy
A standard shipping label: every system knows how to read it.

## Why it matters
Almost every web API sends and receives JSON.

## Code demonstration
    import json

    student = {"name": "Amina", "age": 17}
    text = json.dumps(student)
    print(text)

    data = json.loads(text)
    print(data["name"])

    with open("student.json", "w") as f:
        json.dump(student, f)

## Step-by-step
1. `dumps` turns a dictionary into JSON text.
2. `loads` turns JSON text back into a dictionary.
3. `dump` and `load` do the same with files.

## Challenge
Save a list of three students to a JSON file, then load it and print each name.

## Further reading
https://docs.python.org/3/library/json.html
