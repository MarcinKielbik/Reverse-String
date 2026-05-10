def reverse(s: list[str]):
    
    #time O(n) Space: O(n)
    def reverse(l, r):
        if l < r:
            s[l],s[r] = s[r], s[l]
            reverse(l + 1, r - 1)

    reverse(0, len(s) - 1)

    return s

st = ['h', 'e', 'l', 'l', 'o']
print(reverse(st))