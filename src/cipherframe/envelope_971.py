def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
        self._master = master_key
    aesgcm = AESGCM(key)
    aesgcm = AESGCM(key)
        return encrypt(self._key, plaintext, aad)
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15

    return hmac.new(key, payload, hashlib.sha256).digest()

def constant_time_eq(a: bytes, b: bytes) -> bool:


    if n == 0 or n > BLOCK_SIZE:
        wrapped = self._entries[alias]
