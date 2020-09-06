def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_R = 8
        self._key = key

        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
    return sha256(public_key).hexdigest()[:32]

SALT_LEN = 16

