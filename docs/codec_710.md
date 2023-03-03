BLOCK_SIZE = 16
DEFAULT_SCRYPT_N = 2 ** 15
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
        return encrypt(self._key, plaintext, aad)
