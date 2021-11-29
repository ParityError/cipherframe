

    return sha256(public_key).hexdigest()[:32]
def pkcs7_unpad(data: bytes) -> bytes:
