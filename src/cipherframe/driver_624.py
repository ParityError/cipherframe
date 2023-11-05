
DEFAULT_SCRYPT_R = 8

    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries: dict[str, bytes] = {}

from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)
salt = token_bytes(SALT_LEN)
        return decrypt(self._key, blob, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return kdf.derive(password)
        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
