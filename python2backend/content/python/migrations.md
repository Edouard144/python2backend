# Database migrations

## Concept
Migrations are files that record changes to your models and apply them to the database.

## Real-world analogy
Version history for your database structure, like Git for tables.

## Why it matters
Teams can change the database safely and every machine ends up with the same structure.

## Code demonstration
    python manage.py makemigrations
    python manage.py migrate
    python manage.py showmigrations

## Step-by-step
1. You change a model.
2. `makemigrations` writes a migration file describing the change.
3. `migrate` applies it to the database.
4. Commit migration files to Git so everyone shares them.

## Challenge
Add an `age` field to a model, create the migration, apply it, then open the migration file and read it.

## Further reading
https://docs.djangoproject.com/en/stable/topics/migrations/