



    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
salt = token_bytes(SALT_LEN)
raise InvalidTag('authentication failed')
