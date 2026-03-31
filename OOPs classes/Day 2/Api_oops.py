"""# Build a class called APIResponse
# It should store: status_code, body, headers
# It should have these methods:
#   is_success()  → returns True if status_code is 200-299
#   is_error()    → returns True if status_code is 400 or above
#   has_key(key)  → returns True if key exists in body dict"""

class APIResponse:
    def __init__(self,status_code,body,headers):
        self.status_code=status_code
        self.body=body
        self.headers=headers

    def is_success(self):
        if 200 <= self.status_code <=299:
            return True
        return False

    def is_error(self):
        if self.status_code >= 400:
            return True
        return False
    def has_key(self,key):
        if key in self.body:
            return True
        return False
r1 = APIResponse(200, {"user": "jeevana", "token": "abc123"}, {"Content-Type": "application/json"})
r2 = APIResponse(404, {"error": "not found"}, {})
r3 = APIResponse(500, {}, {})
print(r1.is_success())
print(r1.is_error())
print(r1.has_key("token"))

"""without if-else"""
class API:
    def __init__(self, status_code, body, headers):
     self.status_code = status_code
     self.body = body
     self.headers = headers

    def success(self):
        return 200 <=