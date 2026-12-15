# Sessions

## Concept
Django sessions store data about a visitor on the server and identify them with a cookie.

## Real-world analogy
A cloakroom: you keep a small ticket, and your belongings stay with the staff.

## Why it matters
Login, shopping carts and "remember my choice" features all rely on sessions.

## Code demonstration
    def add_to_cart(request, product_id):
        cart = request.session.get("cart", [])
        cart.append(product_id)
        request.session["cart"] = cart
        return redirect("cart")

    def clear_cart(request):
        request.session.pop("cart", None)
        return redirect("cart")

## Step-by-step
1. `request.session` works like a dictionary.
2. Django saves it in the database by default.
3. The browser only holds a session ID in a cookie.
4. Store small values only, never large objects or secrets.

## Challenge
Build a page that counts how many times the current visitor has opened it.

## Further reading
https://docs.djangoproject.com/en/stable/topics/http/sessions/