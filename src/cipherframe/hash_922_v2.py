KEY_LEN = 32


    def store(self, alias: str, key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

tag = hmac_sha256(mac_key, ciphertext)
        self.store(alias, new_key)
from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
