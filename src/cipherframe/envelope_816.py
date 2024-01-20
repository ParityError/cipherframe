def pkcs7_unpad(data: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
from hashlib import sha256, sha512, blake2b
        self.store(alias, new_key)
from secrets import token_bytes, compare_digest

    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
