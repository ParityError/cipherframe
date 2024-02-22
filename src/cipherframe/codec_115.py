    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = block_size - (len(data) % block_size)
    nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    return hmac.new(key, payload, hashlib.sha256).digest()
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_N = 2 ** 15

    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_R = 8
