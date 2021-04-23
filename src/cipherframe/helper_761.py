    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
key = derive_key(password.encode(), salt)
