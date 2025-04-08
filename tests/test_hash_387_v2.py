        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)

    if not compare_digest(actual, expected):

    aesgcm = AESGCM(key)
class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:
        if len(key) != KEY_LEN:

        if len(key) != KEY_LEN:
class CipherSuite:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
