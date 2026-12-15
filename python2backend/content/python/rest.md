# REST architecture

## Concept
REST is a set of conventions for designing web APIs around resources, URLs and HTTP methods.

## Real-world analogy
A library catalogue: every book has one address, and a few standard actions (find, add, remove) work the same everywhere.

## Why it matters
Predictable APIs are easier to build, use and document. Django REST Framework follows these conventions.

## Code demonstration
    GET     /api/books/        -> list books
    POST    /api/books/        -> create a book
    GET     /api/books/7/      -> read book 7
    PUT     /api/books/7/      -> replace book 7
    DELETE  /api/books/7/      -> delete book 7

## Step-by-step
1. URLs name things (nouns), like `/books/`, not actions like `/getBooks`.
2. HTTP methods say what to do with the thing.
3. Each request carries everything the server needs, because the server keeps no memory between requests.
4. Responses use JSON and proper status codes.

## Challenge
Design the REST URLs and methods for a school API with students and their grades.

## Further reading
https://developer.mozilla.org/en-US/docs/Glossary/REST