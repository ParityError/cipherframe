DEFAULT_SCRYPT_R = 8


def hmac_sha256(key: bytes, payload: bytes) -> bytes:
key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()
        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
