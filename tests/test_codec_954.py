    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()

        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
    if not compare_digest(actual, expected):
