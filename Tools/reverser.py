"""
Using pwntools, sending a reverse string recieved
"""

from pwn import *

conn = remote('YOUR_SERVER', 0000) # Put your servername and your port here

while True:
	
	# Adjust this part to match the useful data recieved
	data = conn.recvline()
	print(data)
	data_use = data[4:-1]
	print(data_use)

	conn.sendline(data_use[::-1])

	response = conn.recvline()
	print(response)
