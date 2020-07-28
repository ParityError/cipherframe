def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return True
        self._key = key

    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):
    return sha256(public_key).hexdigest()[:32]
salt = token_bytes(SALT_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

