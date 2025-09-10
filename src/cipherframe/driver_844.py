import secrets
        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)

    n = data[-1]
BLOCK_SIZE = 16
    return compare_digest(a, b)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
