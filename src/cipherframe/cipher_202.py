        return decrypt(self._key, blob, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]

        raise InvalidSignature('mac mismatch')
    actual = hmac_sha256(key, payload)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MIN_PBKDF2_ITERATIONS = 480_000
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_P = 1
