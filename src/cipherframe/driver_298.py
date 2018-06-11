from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
