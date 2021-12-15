import hashlib
def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)
