    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_N = 2 ** 15
    return hmac.new(key, payload, hashlib.sha256).digest()


    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from hashlib import sha256, sha512, blake2b
