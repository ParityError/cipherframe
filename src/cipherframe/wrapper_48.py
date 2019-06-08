
    def store(self, alias: str, key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib
        wrapped = self._entries[alias]


        self._master = master_key
    def __init__(self, key: bytes):

    return True
    def fetch(self, alias: str) -> bytes:
    if not compare_digest(actual, expected):


    return AESGCM(key).decrypt(nonce, ct, aad)
