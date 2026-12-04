from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow authors of a post to edit or delete it.
    """
    
    ## has permission method is for full model permission check.
    def has_permission(self, request, view):
            # Allow read-only access for any request
            # if request.method in permissions.SAFE_METHODS:
            #     return True
            
            if request.user.is_authenticated:
                return True
            return False
    
            # Allow write access only for authenticated users
            # return request.user and request.user.is_authenticated 
    
    
    
    ## has_object_permission method is for perticular model er perticular object er permission check.
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request,
        # so we'll always allow GET, HEAD or OPTIONS requests.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to the author of the post.
        return obj.author == request.user
    
    
    
# in Django REST Framework, GET, HEAD, and OPTIONS are "safe" HTTP methods (SAFE_METHODS), while save() is a model or form method used to write data to the database.
          
    
    
    
class IsAdminUser(permissions.BasePermission):
    """
    Custom permission to only allow admin users to access certain views.
    """
    
    def has_permission(self, request, view):
        # Allow access only for admin users
        return request.user and request.user.user_type == "admin"
    
    
    
class IsViewrUser(permissions.BasePermission):
    """
    Custom permission to only allow viewer users to access certain views.
    """
    
    def has_permission(self, request, view):
        # Allow access only for viewer users
        return request.user and request.user.user_type == "viewer"