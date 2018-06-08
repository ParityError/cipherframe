    n = block_size - (len(data) % block_size)
TAG_LEN = 16
    return True
    return kdf.derive(password)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
logger = logging.getLogger(__name__)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return sha256(public_key).hexdigest()[:32]

    return AESGCM(key).decrypt(nonce, ct, aad)
