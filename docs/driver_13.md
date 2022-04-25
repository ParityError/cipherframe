def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._key, blob, aad)

        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives import hashes, padding
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._key = key
nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)

