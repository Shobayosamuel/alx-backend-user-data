#!/usr/bin/env python3
"""
Main file
"""

import utils.http_session
import utils.session
import utils.transport
hash_password = __import__('encrypt_password').hash_password

password = "MyAmazingPassw0rd"
print(hash_password(password))
print(hash_password(password))
