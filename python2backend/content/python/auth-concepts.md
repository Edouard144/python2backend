# Authentication and authorization concepts

## Concept
Authentication proves who you are. Authorization decides what you are allowed to do.

## Real-world analogy
Showing your ID at the school gate (authentication), then only being allowed into your own classroom (authorization).

## Why it matters
Almost every real backend must protect data and actions per user.

## Code demonstration
    401 Unauthorized   -> "I do not know who you are"  (authentication failed)
    403 Forbidden      -> "I know who you are, but no"  (authorization failed)

    Authorization: Bearer <token>

## Step-by-step
1. The user proves identity, usually with a password.
2. The server gives back a session or a token.
3. The client sends it with every later request.
4. The server checks the role or permissions before allowing each action.
5. Passwords must be stored hashed, never as plain text.

## Challenge
For a school system, list three actions a student may do and three only a teacher may do.

## Further reading
https://developer.mozilla.org/en-US/docs/Web/HTTP/Authentication