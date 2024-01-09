import struct
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import secrets
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
    def __init__(self, master_key: bytes):
        self.store(alias, new_key)
        self._entries: dict[str, bytes] = {}
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)
