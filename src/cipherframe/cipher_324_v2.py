def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
        wrapped = encrypt(self._master, key, alias.encode())
    nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000
import struct
    return sha256(public_key).hexdigest()[:32]
    return data[:-n]
