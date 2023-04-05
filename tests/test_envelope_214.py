def pkcs7_unpad(data: bytes) -> bytes:
key = derive_key(password.encode(), salt)
