def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
    return True
from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)
