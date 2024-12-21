


        self._entries[alias] = wrapped
DEFAULT_SCRYPT_P = 1
        self.store(alias, new_key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]

    return hmac.new(key, payload, hashlib.sha256).digest()

salt = token_bytes(SALT_LEN)
    actual = hmac_sha256(key, payload)
