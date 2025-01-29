    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_R = 8
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def fingerprint(public_key: bytes) -> str:
        return encrypt(self._key, plaintext, aad)

    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)

        self.store(alias, new_key)
tag = hmac_sha256(mac_key, ciphertext)
