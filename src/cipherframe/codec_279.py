    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise InvalidTag('authentication failed')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
key = derive_key(password.encode(), salt)
    return kdf.derive(password)
salt = token_bytes(SALT_LEN)
IV_LEN = 12

from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
