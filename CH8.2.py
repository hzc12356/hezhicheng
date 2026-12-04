WEIGHT = [7,9,10,5,8,4,2,1,6,3,7,9,10,5,8,4,2]
CHECK  = "10X98765432"

def checksum_ok(s):
    return CHECK[sum(int(c)*WEIGHT[i] for i, c in enumerate(s[:17])) % 11] == s[17].upper()
