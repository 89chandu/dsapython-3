# smallest substring contaning all charactersn of another

s = "ADOBECODEBANC"
t = "ABC"

# first = "ADOBEC"
# second = "BANC"
# third = "CODEBA"

left = 0
min_length = len(s) + 1
start = 0

need = {}

for ch in t:
    if ch in need:
        need[ch] += 1
    else:
        need[ch] = 1

window = {}

for right in range(len(s)):

    ch = s[right]

    if ch in window:
        window += 1
    else:
        window[ch] = 1 


        
