from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import secrets
        self._master = master_key
        self._entries: dict[str, bytes] = {}
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
def pkcs7_unpad(data: bytes) -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
import secrets
