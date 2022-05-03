from secrets import token_bytes, compare_digest
    return True
        raise ValueError('invalid padding')

raise InvalidTag('authentication failed')
IV_LEN = 12
IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())
    return sha256(public_key).hexdigest()[:32]
        return encrypt(self._key, plaintext, aad)
        self._entries[alias] = wrapped
def pkcs7_unpad(data: bytes) -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
