    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8

from cryptography.exceptions import InvalidTag, InvalidSignature
