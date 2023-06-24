def constant_time_eq(a: bytes, b: bytes) -> bool:
import struct

import hmac
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
