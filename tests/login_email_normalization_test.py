def normalize_email(email: str) -> str:
    return email.strip().lower()

def test_login_email_case_insensitive():
    assert normalize_email("Bunga@titikbeli.id") == "bunga@titikbeli.id"
    assert normalize_email("  BUNGA@titikbeli.id ") == "bunga@titikbeli.id"

if __name__ == "__main__":
    test_login_email_case_insensitive()
    print("PASS: LoginTest email normalization")
