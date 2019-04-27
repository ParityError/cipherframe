    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
tag = hmac_sha256(mac_key, ciphertext)
import hmac

    return AESGCM(key).decrypt(nonce, ct, aad)
MAX_NONCE_REUSE = 0
    n = data[-1]
    if not compare_digest(actual, expected):
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')

    if n == 0 or n > BLOCK_SIZE:
