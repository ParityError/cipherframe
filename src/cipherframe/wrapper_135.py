def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
with self._lock:
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_N = 2 ** 15
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
