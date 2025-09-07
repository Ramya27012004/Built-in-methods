s='ge4t Ready for r2ainy sea0ason'
print(s.upper())
print(s)
print(s.lower())
s='Hello World Bye world'
print(s.swapcase())
print(s.title())
print(s.count('l'))
print(s.count('H'))
print(s.count('a'))
print(s.count('l',3,10))
print(s.count('o',2,15))
print(s.count('o',3))
print(s.count('B',5))
s='vaathi coming'
print(s.split('i'))
print(s.split('b'))
print(s.split())
s='vaathi coming abcd ijk'
print(s.split('i',2))
print(s.split('i',6))
print(s.split('i',0))
print(s.replace('a','r'))
print(s.replace('a','z',2))
s='hello world'
print(s.replace('ll','a'))
print(s.replace('l','a',2))
print(s.replace('i','m',20))
s='we will not take holiday'
print(s[1])
print(s.index('e'))
print(s.index('ll'))
print(s.index('w'))
print(s.index('w',1))
print(s.index('w',3))
print(s.index('o',5))
print(s.index('o',2,15))
s='abcdabcdab'
print(s.index('a'))
print(s.index('a',s.index('a')+1))
print(s.index('a',s.index('a',s.index('a')+1)+1))
print(s.rindex('a'))
print(s.rindex('b',2))
print(s.rindex('b',2,7))
print(s.rindex('a',0,s.rindex('a')))
print(s.rindex('a',0,s.rindex('a',0,s.rindex('a'))))
print(s.rindex('b'))
print(s.rindex('b',0,s.rindex('b')))
print(s.rindex('b',0,s.rindex('b',0,s.rindex('b'))))
print(s.rindex('c',0,s.rindex('c')))
s='abcdabcdab'
print(s.find('a'))
print(s.find('m'))
print(s.find('c',3))
print(s.find('d',2,6))
print(s.rfind('a'))
print(s.rfind('b',2,5))
print(s.rfind('m'))
print(s.rfind('b',4))
print(s.isupper())
print(s.islower())
s='ABCD'
print(s.isupper())
s='123'
print(s.isdigit())
s="123afgxhf"
print(s.isalpha())
s='b'
print('a'<=s<='z')
print('a'<=s<='z' or 'A'<=s<='Z')
print('a'<=s<='z' and 'A'<=s<='Z')
s='@'
print('A'<=s<='B')
print('a'<=s<='b' or 'A'<=s<='B' or '0'<=s<='9')
print(not ('A'<=s<='B' or 'a'<=s<='b' or '0'<=s<='9'))
s='abcdcba'
print(s.strip('a'))
s='abcaabaacba'
print(s.strip('a'))
print(s.strip('b'))
s=' abc cba'
print(s.strip())
s='aabacdabcbab'
print(s.strip('ab'))
print(s.strip('e'))
s='aabacdabcbab'
print(s.strip('a'))
print(s.rstrip('b'))
s='hello'
print(max(s))
print(min(s))

print(sorted(s))
s='world'
print(sorted(s))
print(sorted(s,reverse=True))
print(sorted(s,reverse=False))
print(s.capitalize())
s='Gwelo  HEllo Bye '
print(s.capitalize())



