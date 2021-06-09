        raise InvalidSignature('mac mismatch')

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
