key = derive_key(password.encode(), salt)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise ValueError('nonce reuse detected')
