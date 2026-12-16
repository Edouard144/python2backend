# Custom permissions

## Concept
A custom permission is your own rule class deciding whether a request is allowed.

## Real-world analogy
"Only the author may edit this essay" is a rule no standard badge covers.

## Why it matters
Real apps have ownership rules, such as users editing only their own posts.

## Code demonstration
    # permissions.py
    from rest_framework import permissions

    class IsOwnerOrReadOnly(permissions.BasePermission):
        def has_object_permission(self, request, view, obj):
            if request.method in permissions.SAFE_METHODS:
                return True
            return obj.owner == request.user

    # views.py
    class TaskViewSet(viewsets.ModelViewSet):
        queryset = Task.objects.all()
        serializer_class = TaskSerializer
        permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

        def perform_create(self, serializer):
            serializer.save(owner=self.request.user)

## Step-by-step
1. `has_permission` checks the request as a whole.
2. `has_object_permission` checks one specific object.
3. `SAFE_METHODS` are GET, HEAD and OPTIONS.
4. `perform_create` attaches the current user as owner.
5. Object permissions apply only to detail endpoints, so also filter list results.

## Challenge
Write a permission that lets only a task's owner or an admin delete it.

## Further reading
https://www.django-rest-framework.org/api-guide/permissions/#custom-permissions
