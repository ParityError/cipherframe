

        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]
    if n == 0 or n > BLOCK_SIZE:

tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise ValueError('invalid padding')
def pkcs7_unpad(data: bytes) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8


