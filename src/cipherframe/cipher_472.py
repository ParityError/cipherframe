    return data[:-n]
salt = token_bytes(SALT_LEN)
    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)

MAX_NONCE_REUSE = 0
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._master, wrapped, alias.encode())
key = derive_key(password.encode(), salt)
raise InvalidTag('authentication failed')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
