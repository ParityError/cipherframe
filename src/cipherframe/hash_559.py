from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
