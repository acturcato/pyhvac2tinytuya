from pyhvac2tinytuya import convert2b64, convert2headkey

# Convert to Base64 format
b64 = convert2b64('Midea', 'COOLIX protocol', True, 'cool', 23, 'auto')
print(b64)
# Output:
# VBJAESgCeA...AngGKAI=

# Convert to 'head/key' pair
head, key = convert2headkey('Midea', 'COOLIX protocol', False, 'cool', 23, 'auto')
print(head)
# Output:
# 010ED80000000000040015003F00AD00C7

print(key)
# Output:
# 01$$0030B24D7B84E01F@%$$0030B24D7B84E01F@$