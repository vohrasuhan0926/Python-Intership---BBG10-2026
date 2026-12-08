# 5. Merge default settings and user settings (user overrides default)
default_settings = {"theme": "light", "notifications": True, "font_size": 12, "language": "English"}
user_settings = {"theme": "dark", "font_size": 16}

final_settings = default_settings | user_settings
print("5. Combined Settings:", final_settings)