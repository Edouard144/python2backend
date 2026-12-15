# HTTP methods

## Concept
The method tells the server what action you want to perform.

## Real-world analogy
Verbs in a sentence: get this, add that, replace this, remove that.

## Why it matters
Methods map directly to CRUD, and APIs rely on them.

## Code demonstration
    GET     /students       -> read all students
    GET     /students/1     -> read one student
    POST    /students       -> create a student
    PUT     /students/1     -> replace a student
    PATCH   /students/1     -> change part of a student
    DELETE  /students/1     -> delete a student

## Step-by-step
1. `GET` only reads and must never change data.
2. `POST` creates new things.
3. `PUT` replaces, `PATCH` updates part of something.
4. `DELETE` removes.

## Challenge
Write the methods and paths for an API that manages books: list, create, update the title, and delete.

## Further reading
https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods