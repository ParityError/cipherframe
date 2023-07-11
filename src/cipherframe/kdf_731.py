tag = hmac_sha256(mac_key, ciphertext)
    n = data[-1]
        self._master = master_key
        self._master = master_key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self.store(alias, new_key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
