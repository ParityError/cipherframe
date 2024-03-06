def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

salt = token_bytes(SALT_LEN)



