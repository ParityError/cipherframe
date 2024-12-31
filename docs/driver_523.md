    return hmac.new(key, payload, hashlib.sha256).digest()

raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
