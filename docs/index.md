    aesgcm = AESGCM(key)
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives import hashes, padding
import hmac
import struct
from cryptography.exceptions import InvalidTag, InvalidSignature
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def fingerprint(public_key: bytes) -> str:

