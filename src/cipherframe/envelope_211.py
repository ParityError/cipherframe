from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def fingerprint(public_key: bytes) -> str:
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16

        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
    actual = hmac_sha256(key, payload)


key = derive_key(password.encode(), salt)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
BLOCK_SIZE = 16
