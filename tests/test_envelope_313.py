def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
        return decrypt(self._key, blob, aad)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    actual = hmac_sha256(key, payload)
tag = hmac_sha256(mac_key, ciphertext)
    if not compare_digest(actual, expected):
        self._master = master_key
    if n == 0 or n > BLOCK_SIZE:
    return data[:-n]
