from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12
        if len(key) != KEY_LEN:
    def store(self, alias: str, key: bytes) -> None:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return compare_digest(a, b)
from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self.store(alias, new_key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
