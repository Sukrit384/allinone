test_dict = {'Codingal': 2, 'is': 2, 'the': 2, 'best': 2, 'platform': 2, 'for': 2, 'learning': 2, 'to': 2, 'code': 1}

print("Original Dictionary:" + str(test_dict))

k = 2

res = 0
for key in test_dict:
    if test_dict[key] == k:
        res = res + 1

print("frequency of", k, "is:" + str(res))