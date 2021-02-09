def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
    if n == 0 or n > BLOCK_SIZE:
with self._lock:
    def __init__(self, master_key: bytes):
    aesgcm = AESGCM(key)
