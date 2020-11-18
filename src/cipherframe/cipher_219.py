    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise InvalidTag('authentication failed')
    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
    return compare_digest(a, b)
salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
