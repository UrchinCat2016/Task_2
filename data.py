REGISTRATION_FIELDS = ["email", "password", "name"]
LOGIN_FIELDS = ["email", "password"]
PROFILE_FIELDS = ["email", "name"]
UPDATE_FIELDS = ["email", "name", "password"]

USER_EXISTS_RESPONSE = {"success": False, "message": "User already exists"}
REQUIRED_FIELDS_RESPONSE = {
    "success": False,
    "message": "Email, password and name are required fields",
}
INCORRECT_CREDENTIALS_RESPONSE = {
    "success": False,
    "message": "email or password are incorrect",
}
UNAUTHORIZED_RESPONSE = {"success": False, "message": "You should be authorised"}
NO_INGREDIENTS_RESPONSE = {"success": False, "message": "Ingredient ids must be provided"}
INTERNAL_SERVER_ERROR = "Internal Server Error"
EMPTY_INGREDIENTS = []
INVALID_INGREDIENTS = ["invalid-ingredient-hash"]
