p = input()

# p_low = p.lower()
p_low = p.lower().replace(" ", "")
p_revers = p_low[::-1]
if p_low == p_revers:
    print("YES")
else:
    print("NO")