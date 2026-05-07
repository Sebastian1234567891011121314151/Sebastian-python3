"""
============================================================
Q2. Review Text Analysis
============================================================
You are given a text file containing customer reviews.
The program must analyse the reviews and generate a rating.

Program Requirements:
- Read the contents of the file "reviews.txt"
- Count the total number of characters in the file
- Count how many reviews contain "good"
- Count how many reviews contain "bad"
- Count how many reviews have more than or equal 20 characters = long review
- Calculate the percentage of good reviews
- Determine the overall rating:
    70% and above → Positive
    40% to 69% → Mixed
    Below 40% → Negative
- Save the results into "review_results.txt" and also print the results to the console

Note:
- The counting must be case-insensitive
- The percentage must be rounded to 2 decimal places
- If there are no valid reviews, the percentage should be 0

Print and save the result in this format:
    Review Text Analysis
    ------------------------------
    Total Characters: <number>
    Good Reviews: <number>
    Bad Reviews: <number>
    Long Reviews: <number>
    Short Reviews: <number>
    Percentage of Good Reviews: <value>%
    Overall Rating: <rating>

============================================================
"""

# ============================================================
# Step 1: Read file contents
# ============================================================
with open("reviews.txt", "r") as file:
    content = file.read().lower()


# ============================================================
# Step 3: Count characters and good or bad reviews
# ============================================================
good_count = 0
bad_count = 0
long_reviews=0
short_reviews=0

for i,line in enumerate("reviews.txt"):
    reviews2=line.split()
    characters=len(line)
    if characters>=20:
        long_reviews+=1
    else:
        short_reviews+=1

reviews = content.split()
total_characters = len(content)
for review in reviews:
    if "good" in review:
        good_count += 1
    if "bad" in review:
        bad_count += 1


# ============================================================
# Step 4: Calculate percentage and rating
# ============================================================


total_reviews = len(reviews)

if total_reviews == 0:
    percentage = 0
else:
    percentage = round((good_count / total_reviews) * 100, 2)

if percentage >= 70:
    rating = "Positive"
elif percentage >= 40:
    rating = "Mixed"
else:
    rating = "Negative"
# ============================================================
# Step 5: Write results to file
# ============================================================

result = "Review Text Analysis\n"
result += "------------------------------\n"
result += "Total Characters: " + str(total_characters) + "\n"
result += "Good Reviews: " + str(good_count) + "\n"
result += "Bad Reviews: " + str(bad_count) + "\n"
result += "Long Reviews:" +str(long_reviews)+ "\n"
result += "Short Reviews:" + str(short_reviews) + "\n"
result += "Percentage of Good Reviews: " + str(percentage) + "%\n"
result += "Overall Rating: " + rating

with open("review_results.txt", "w") as file:
    file.write(result)

# ============================================================
# Step 6: Print results to console
# ============================================================

print(result)