s=[2,2,3,4]
hash_map={}

for i in range(len(s)):
    hash_map[s[i]]=hash_map.get(s[i],0)+1

print(hash_map)

print(len(hash_map))

