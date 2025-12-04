
    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class CipherSuite:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


import hmac
        self.store(alias, new_key)
    nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
