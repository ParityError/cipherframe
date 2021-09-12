    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
salt = token_bytes(SALT_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
