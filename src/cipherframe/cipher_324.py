
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return AESGCM(key).decrypt(nonce, ct, aad)

    n = data[-1]
        if len(key) != KEY_LEN:
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def fetch(self, alias: str) -> bytes:
