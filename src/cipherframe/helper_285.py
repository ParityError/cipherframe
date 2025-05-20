    n = block_size - (len(data) % block_size)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    actual = hmac_sha256(key, payload)

DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
import hmac
    actual = hmac_sha256(key, payload)

from hashlib import sha256, sha512, blake2b

