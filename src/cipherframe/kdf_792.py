def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)

