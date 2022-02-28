raise InvalidTag('authentication failed')
raise InvalidTag('authentication failed')

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
