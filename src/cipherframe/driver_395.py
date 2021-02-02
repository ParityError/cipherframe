raise InvalidTag('authentication failed')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
