from pydantic import BaseModel, EmailStr, field_validator

class User(BaseModel):
    name: str
    email: EmailStr
    account_id: int

    @field_validator("account_id")
    def validate_account_id(cls, value):
        if value <= 0:
            raise ValueError("account_id doit être positif!")
        return value

# Test 1 - Correct
user1 = User(name="Salah", email="salah@gmail.com", account_id=123)
print("✅ User créé:", user1)
print("📄 JSON:", user1.model_dump_json())
print("📦 Dict:", user1.model_dump())

# Test 2 - Erreur validation
try:
    user2 = User(name="Ali", email="ali@gmail.com", account_id=-5)
except Exception as e:
    print("❌ Erreur account_id négatif:", e)

# Test 3 - Erreur email
try:
    user3 = User(name="Ali", email="pasunemail", account_id=1)
except Exception as e:
    print("❌ Erreur email invalide:", e)