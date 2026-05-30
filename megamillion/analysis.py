from collections import Counter
import statistics

# Past 25 Mega Millions draws (newest first)
draws = [
    ("05/26/2026", [1, 5, 49, 51, 59], 7),
    ("05/22/2026", [3, 22, 34, 54, 61], 8),
    ("05/19/2026", [10, 26, 34, 56, 64], 6),
    ("05/15/2026", [17, 23, 25, 52, 61], 3),
    ("05/12/2026", [17, 32, 35, 40, 47], 17),
    ("05/08/2026", [37, 47, 49, 51, 58], 16),
    ("05/05/2026", [12, 22, 50, 51, 55], 10),
    ("05/01/2026", [16, 21, 27, 41, 61], 24),
    ("04/28/2026", [14, 36, 41, 47, 66], 15),
    ("04/24/2026", [7, 16, 32, 35, 40], 12),
    ("04/21/2026", [1, 36, 43, 56, 58], 7),
    ("04/17/2026", [38, 43, 44, 49, 62], 8),
    ("04/14/2026", [17, 21, 24, 57, 69], 12),
    ("04/10/2026", [3, 18, 36, 42, 49], 6),
    ("04/07/2026", [5, 15, 22, 33, 37], 2),
    ("04/03/2026", [31, 45, 62, 63, 68], 15),
    ("03/31/2026", [18, 35, 45, 60, 65], 17),
    ("03/27/2026", [13, 27, 28, 41, 62], 16),
    ("03/24/2026", [4, 13, 52, 53, 69], 10),
    ("03/20/2026", [11, 20, 51, 55, 63], 4),
    ("03/17/2026", [4, 11, 18, 38, 50], 24),
    ("03/13/2026", [6, 19, 36, 40, 55], 9),
    ("03/10/2026", [16, 21, 30, 35, 65], 7),
    ("03/06/2026", [8, 19, 26, 38, 42], 24),
    ("03/03/2026", [7, 21, 53, 54, 62], 16),
]

print("=" * 60)
print("   MEGA MILLIONS - DEEP NUMBER ANALYSIS")
print("=" * 60)

# 1. SUM ANALYSIS - total sum of each draw
print("\n[1] SUM OF EACH DRAW")
print("-" * 40)
sums = []
for date, nums, mb in draws:
    s = sum(nums)
    sums.append(s)
    print(f"  {date}: {nums} = {s}")
print(f"\n  Average sum: {statistics.mean(sums):.1f}")
print(f"  Median sum:  {statistics.median(sums):.1f}")
print(f"  Min sum: {min(sums)}, Max sum: {max(sums)}")
print(f"  Std deviation: {statistics.stdev(sums):.1f}")

# 2. GAP ANALYSIS - difference between consecutive numbers in each draw
print("\n\n[2] GAP BETWEEN NUMBERS IN EACH DRAW")
print("-" * 40)
all_gaps = []
for date, nums, mb in draws:
    gaps = [nums[i+1] - nums[i] for i in range(4)]
    all_gaps.extend(gaps)
    print(f"  {date}: {nums} -> gaps: {gaps}")
gap_freq = Counter(all_gaps)
print(f"\n  Average gap: {statistics.mean(all_gaps):.1f}")
print(f"  Most common gaps: {gap_freq.most_common(10)}")

# 3. ODD/EVEN RATIO
print("\n\n[3] ODD vs EVEN RATIO PER DRAW")
print("-" * 40)
for date, nums, mb in draws:
    odds = sum(1 for n in nums if n % 2 == 1)
    evens = 5 - odds
    print(f"  {date}: {nums} -> Odd:{odds} Even:{evens}")
odd_counts = [sum(1 for n in nums if n % 2 == 1) for _, nums, _ in draws]
print(f"\n  Average odd count: {statistics.mean(odd_counts):.1f} out of 5")

# 4. HIGH/LOW RATIO (1-35 = low, 36-70 = high)
print("\n\n[4] LOW (1-35) vs HIGH (36-70) RATIO")
print("-" * 40)
for date, nums, mb in draws:
    lows = sum(1 for n in nums if n <= 35)
    highs = 5 - lows
    print(f"  {date}: {nums} -> Low:{lows} High:{highs}")
low_counts = [sum(1 for n in nums if n <= 35) for _, nums, _ in draws]
print(f"\n  Average low count: {statistics.mean(low_counts):.1f} out of 5")

# 5. CONSECUTIVE NUMBER PAIRS
print("\n\n[5] CONSECUTIVE NUMBER PAIRS")
print("-" * 40)
consec_count = 0
for date, nums, mb in draws:
    pairs = [(nums[i], nums[i+1]) for i in range(4) if nums[i+1] - nums[i] == 1]
    if pairs:
        consec_count += 1
        print(f"  {date}: {nums} -> consecutive: {pairs}")
print(f"\n  Draws with consecutives: {consec_count}/{len(draws)} ({consec_count/len(draws)*100:.0f}%)")

# 6. NUMBER RANGE (max - min in each draw)
print("\n\n[6] SPREAD (MAX - MIN) PER DRAW")
print("-" * 40)
spreads = []
for date, nums, mb in draws:
    spread = nums[-1] - nums[0]
    spreads.append(spread)
    print(f"  {date}: {nums} -> spread: {spread}")
print(f"\n  Average spread: {statistics.mean(spreads):.1f}")
print(f"  Min spread: {min(spreads)}, Max spread: {max(spreads)}")

# 7. DECADE DISTRIBUTION (1-10, 11-20, 21-30, etc.)
print("\n\n[7] DECADE DISTRIBUTION")
print("-" * 40)
decade_totals = Counter()
for _, nums, _ in draws:
    for n in nums:
        decade = (n - 1) // 10
        decade_totals[decade] += 1
for d in range(7):
    low = d * 10 + 1
    high = (d + 1) * 10
    count = decade_totals[d]
    bar = "#" * count
    print(f"  {low:2d}-{high:2d}: {count:2d} {bar}")

# 8. DRAW-TO-DRAW REPEATS
print("\n\n[8] NUMBERS REPEATING FROM PREVIOUS DRAW")
print("-" * 40)
for i in range(len(draws) - 1):
    curr = set(draws[i][1])
    prev = set(draws[i+1][1])
    repeats = curr & prev
    if repeats:
        print(f"  {draws[i][0]} repeated from {draws[i+1][0]}: {sorted(repeats)}")

# 9. MEGA BALL ANALYSIS
print("\n\n[9] MEGA BALL PATTERNS")
print("-" * 40)
print(f"  All mega balls: {[mb for _, _, mb in draws]}")
mb_freq = Counter(all_mega for _, _, all_mega in draws)
print(f"  Frequency: {mb_freq.most_common()}")
mb_diffs = [abs(draws[i][2] - draws[i+1][2]) for i in range(len(draws)-1)]
print(f"  Avg change between draws: {statistics.mean(mb_diffs):.1f}")

# 10. MODULO PATTERNS
print("\n\n[10] MODULO PATTERNS (mod 5, mod 10)")
print("-" * 40)
mod5_all = Counter()
mod10_all = Counter()
for _, nums, _ in draws:
    for n in nums:
        mod5_all[n % 5] += 1
        mod10_all[n % 10] += 1
print(f"  Mod 5 distribution:  {dict(sorted(mod5_all.items()))}")
print(f"  Mod 10 distribution: {dict(sorted(mod10_all.items()))}")

# 11. POSITION ANALYSIS - what numbers appear in each position (1st, 2nd, etc.)
print("\n\n[11] POSITION ANALYSIS (sorted order)")
print("-" * 40)
for pos in range(5):
    pos_nums = [nums[pos] for _, nums, _ in draws]
    print(f"  Position {pos+1}: min={min(pos_nums):2d} max={max(pos_nums):2d} avg={statistics.mean(pos_nums):.1f} | {pos_nums}")

print("\n" + "=" * 60)
print("   SUMMARY - PATTERNS DETECTED")
print("=" * 60)
print(f"\n  Typical sum range: {statistics.mean(sums)-statistics.stdev(sums):.0f} - {statistics.mean(sums)+statistics.stdev(sums):.0f}")
print(f"  Typical spread: {statistics.mean(spreads)-statistics.stdev(spreads):.0f} - {statistics.mean(spreads)+statistics.stdev(spreads):.0f}")
print(f"  Typical odd/even: {round(statistics.mean(odd_counts))}/{5-round(statistics.mean(odd_counts))}")
print(f"  Typical low/high: {round(statistics.mean(low_counts))}/{5-round(statistics.mean(low_counts))}")
print(f"  Most common gaps: {[g for g,_ in gap_freq.most_common(5)]}")
print(f"  Hottest decades: 31-40 and 51-60 range")
print(f"  Mega ball favorites: {[n for n,_ in mb_freq.most_common(5)]}")
