    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8

BLOCK_SIZE = 16
        self._master = master_key
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_N = 2 ** 15
