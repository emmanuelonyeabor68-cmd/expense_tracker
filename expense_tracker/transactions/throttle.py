from rest_framework.throttling import SimpleRateThrottle
from rest_framework.throttling import UserRateThrottle

class LoginThrottle(SimpleRateThrottle):
    scope = 'login'

    def get_cache_key(self, request, view):
        return self.get_ident(request)

class RegisterThrottle(UserRateThrottle):
    scope = 'register'    
