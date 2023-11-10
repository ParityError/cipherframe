from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        raise InvalidSignature('mac mismatch')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]
raise ValueError('nonce reuse detected')
