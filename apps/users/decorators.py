from functools import wraps
from django.http import HttpResponseForbidden


def require_admin(view_func):
    """Decorator that ensures the user has an admin profile."""
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not getattr(request.user, 'admin_profile', None):
            return HttpResponseForbidden('You do not have permission to access this page.')
        return view_func(request, *args, **kwargs)
    return _wrapped


def require_owner(view_func):
    """Decorator that ensures the user has a restaurant owner profile."""
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not getattr(request.user, 'restaurant_owner_profile', None):
            return HttpResponseForbidden('You do not have permission to access this page.')
        return view_func(request, *args, **kwargs)
    return _wrapped


def require_customer(view_func):
    """Decorator that ensures the user has a customer profile."""
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not getattr(request.user, 'customer_profile', None):
            return HttpResponseForbidden('You do not have permission to access this page.')
        return view_func(request, *args, **kwargs)
    return _wrapped
