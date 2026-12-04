numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

# Step 1: Count frequency
appearance_count = {}

for num in numbers:
    if num not in appearance_count:
        appearance_count[num] = 1
    else:
        appearance_count[num] += 1

# Step 2: Track highest and second-highest frequency
maximum = 0
second_maximum = 0

most_frequent = None
second_frequent = None

for num, count in appearance_count.items():

    if count > maximum:
        second_maximum = maximum
        second_frequent = most_frequent

        maximum = count
        most_frequent = num

    elif count > second_maximum and count != maximum:
        second_maximum = count
        second_frequent = num

# Step 3: Print result
print("Frequency:", appearance_count)
print("Most frequent:", most_frequent)
print("Second most frequent:", second_frequent)