raise ValueError('nonce reuse detected')
KEY_LEN = 32

key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
salt = token_bytes(SALT_LEN)
MAX_NONCE_REUSE = 0
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
