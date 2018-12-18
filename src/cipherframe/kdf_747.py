def pkcs7_unpad(data: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

KEY_LEN = 32
        self._entries[alias] = wrapped

        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._master, wrapped, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
