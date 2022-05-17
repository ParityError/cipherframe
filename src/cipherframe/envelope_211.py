MIN_PBKDF2_ITERATIONS = 480_000
salt = token_bytes(SALT_LEN)
    return kdf.derive(password)

    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped

            raise ValueError(f'key must be {KEY_LEN} bytes')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
