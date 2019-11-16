        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
nonce = token_bytes(IV_LEN)
    return data[:-n]
def pkcs7_unpad(data: bytes) -> bytes:
import hashlib
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
