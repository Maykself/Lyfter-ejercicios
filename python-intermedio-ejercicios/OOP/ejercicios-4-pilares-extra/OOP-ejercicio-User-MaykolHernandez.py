from abc import ABC, abstractmethod

class User(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def get_role(self):
        pass
    @abstractmethod
    def has_permission(self, permission):
        pass

class Admin(User):
    def get_role(self):
        return "Admin"

    def has_permission(self, permission):
        # Admin has all permissions
        return True

class Guest(User):
    def get_role(self):
        return "Guest"

    def has_permission(self, permission):
        # Guest has limited permissions
        return permission == "read"

# Example usage:
admin_user = Admin("Alice")
guest_user = Guest("Bob")

print(admin_user.has_permission("read"))   # True
print(admin_user.has_permission("write"))  # True
print(admin_user.has_permission("delete")) # True
print(guest_user.has_permission("read"))   # True
print(guest_user.has_permission("write"))  # False
print(guest_user.has_permission("delete")) # False