from collections import Counter
import random

draws = [
    ([1, 5, 49, 51, 59], 7),
    ([3, 22, 34, 54, 61], 8),
    ([10, 26, 34, 56, 64], 6),
    ([17, 23, 25, 52, 61], 3),
    ([17, 32, 35, 40, 47], 17),
    ([37, 47, 49, 51, 58], 16),
    ([12, 22, 50, 51, 55], 10),
    ([16, 21, 27, 41, 61], 24),
    ([14, 36, 41, 47, 66], 15),
    ([7, 16, 32, 35, 40], 12),
    ([1, 36, 43, 56, 58], 7),
    ([38, 43, 44, 49, 62], 8),
    ([17, 21, 24, 57, 69], 12),
    ([3, 18, 36, 42, 49], 6),
    ([5, 15, 22, 33, 37], 2),
    ([31, 45, 62, 63, 68], 15),
    ([18, 35, 45, 60, 65], 17),
    ([13, 27, 28, 41, 62], 16),
    ([4, 13, 52, 53, 69], 10),
    ([11, 20, 51, 55, 63], 4),
    ([4, 11, 18, 38, 50], 24),
    ([6, 19, 36, 40, 55], 9),
    ([16, 21, 30, 35, 65], 7),
    ([8, 19, 26, 38, 42], 24),
    ([7, 21, 53, 54, 62], 16),
]

all_main = [n for nums, _ in draws for n in nums]
all_mega = [mb for _, mb in draws]
main_freq = Counter(all_main)
mega_freq = Counter(all_mega)

hot_main = [n for n, _ in main_freq.most_common(20)]
hot_mega = [n for n, _ in mega_freq.most_common(5)]

results = []
attempts = 0
while len(results) < 3 and attempts < 50000:
    attempts += 1
    pick = random.sample(hot_main, 3) + random.sample(range(1, 71), 2)
    pick = list(set(pick))
    if len(pick) < 5:
        continue
    pick = sorted(random.sample(pick, 5))
    s = sum(pick)
    spread = pick[-1] - pick[0]
    odds = sum(1 for n in pick if n % 2 == 1)
    lows = sum(1 for n in pick if n <= 35)
    if 143 <= s <= 218 and 34 <= spread <= 56 and 2 <= odds <= 4 and 1 <= lows <= 4:
        results.append((pick, random.choice(hot_mega)))

print("")
print("TONIGHT HOT PICKS")
print("-" * 40)
for i, (nums, mb) in enumerate(results, 1):
    print("Set %d: %02d, %02d, %02d, %02d, %02d  Mega Ball: %02d" % (i, nums[0], nums[1], nums[2], nums[3], nums[4], mb))
print("")
print("Good luck!")
