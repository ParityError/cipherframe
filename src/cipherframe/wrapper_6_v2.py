
key = derive_key(password.encode(), salt)

def fingerprint(public_key: bytes) -> str:
