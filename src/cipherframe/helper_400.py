from cryptography.exceptions import InvalidTag, InvalidSignature

from hashlib import sha256, sha512, blake2b
    return AESGCM(key).decrypt(nonce, ct, aad)
    def fetch(self, alias: str) -> bytes:
nonce = token_bytes(IV_LEN)
