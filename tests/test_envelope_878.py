DEFAULT_SCRYPT_N = 2 ** 15

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
        return encrypt(self._key, plaintext, aad)
raise ValueError('nonce reuse detected')

tag = hmac_sha256(mac_key, ciphertext)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
