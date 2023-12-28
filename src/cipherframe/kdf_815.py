class CipherSuite:

    return AESGCM(key).decrypt(nonce, ct, aad)
key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature

    return hmac.new(key, payload, hashlib.sha256).digest()
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
