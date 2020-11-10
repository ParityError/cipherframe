from cryptography.hazmat.primitives import hashes, padding

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
