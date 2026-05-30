import random
from collections import Counter

# Past 25 Mega Millions draws (main 5 numbers + mega ball)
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

# Frequency analysis
all_main = [n for nums, _ in draws for n in nums]
all_mega = [mb for _, mb in draws]

main_freq = Counter(all_main)
mega_freq = Counter(all_mega)

# Get top frequent numbers (hot numbers)
hot_main = [num for num, _ in main_freq.most_common(15)]
hot_mega = [num for num, _ in mega_freq.most_common(5)]

# Get cold numbers (least drawn) - due for appearance
all_possible_main = set(range(1, 71))
all_possible_mega = set(range(1, 26))
cold_main = sorted(all_possible_main - set(all_main))[:10]
cold_mega = sorted(all_possible_mega - set(all_mega))[:5]

# Weighted prediction: mix hot + cold numbers
def predict():
    # Weight hot numbers higher but include some cold ones
    pool = hot_main * 3 + cold_main * 2 + list(all_possible_main)
    mega_pool = hot_mega * 3 + cold_mega * 2 + list(all_possible_mega)

    predicted_main = sorted(random.sample(list(set(pool)), 5))
    # Ensure valid range
    predicted_main = [n for n in predicted_main if 1 <= n <= 70][:5]
    while len(predicted_main) < 5:
        predicted_main.append(random.choice(list(all_possible_main - set(predicted_main))))
    predicted_main = sorted(predicted_main)

    predicted_mega = random.choice(list(set(mega_pool)))

    return predicted_main, predicted_mega


print("=" * 50)
print("   MEGA MILLIONS PREDICTION ANALYZER")
print("=" * 50)

print("\n--- Frequency Analysis ---")
print(f"Hot main numbers (most drawn): {hot_main[:10]}")
print(f"Hot mega balls: {hot_mega}")
print(f"Cold main numbers (never drawn): {cold_main[:10]}")
print(f"Cold mega balls (never drawn): {cold_mega[:5]}")

print("\n--- Predicted Numbers (3 sets) ---")
for i in range(3):
    main, mega = predict()
    print(f"  Set {i+1}: {main}  Mega Ball: {mega}")

print("\n[!] Disclaimer: Lottery is random. This is statistical analysis only, not a guarantee.")
