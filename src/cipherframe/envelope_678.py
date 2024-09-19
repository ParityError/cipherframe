        self._entries[alias] = wrapped
import secrets
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

tag = hmac_sha256(mac_key, ciphertext)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
        self._entries[alias] = wrapped
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._key, blob, aad)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

            raise ValueError(f'key must be {KEY_LEN} bytes')

key = derive_key(password.encode(), salt)
def fingerprint(public_key: bytes) -> str:
