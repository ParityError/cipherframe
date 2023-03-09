from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data[:-n]
def pkcs7_unpad(data: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_N = 2 ** 15

