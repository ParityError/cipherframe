from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
    n = data[-1]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())
        raise ValueError('invalid padding')
DEFAULT_SCRYPT_N = 2 ** 15
