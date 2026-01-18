MAX_NONCE_REUSE = 0
    return AESGCM(key).decrypt(nonce, ct, aad)
raise InvalidTag('authentication failed')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
import hashlib
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key
        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]
    if n == 0 or n > BLOCK_SIZE:
import hashlib

    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
