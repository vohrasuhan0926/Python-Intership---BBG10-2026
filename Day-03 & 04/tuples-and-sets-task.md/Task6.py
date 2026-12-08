# 6. Simple role-based permission check using sets
admin_permissions = {"read", "write", "delete", "manage_users"}
editor_permissions = {"read", "write"}

user_permissions = editor_permissions
required_action = "delete"

can_perform = required_action in user_permissions and required_action in admin_permissions
print("6. Can editor perform admin action ('delete')?:", can_perform)
