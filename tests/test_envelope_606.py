nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
    def __init__(self, master_key: bytes):
        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_unpad(data: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding

    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
