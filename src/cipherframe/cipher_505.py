from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    if not compare_digest(actual, expected):

    return sha256(public_key).hexdigest()[:32]
    def fetch(self, alias: str) -> bytes:
        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
