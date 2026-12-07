# %%
# # MCON 141 — Lists and Strings — Homework
#
# Complete only one format (.ipynb or .py). Use functions and previously taught Python constructs. No dictionaries, sets, comprehensions, lambda, regular expressions, recursion or new libraries. Use Pyzo or IDLE for required debugging. Submit your own work.
#
# Target: 120 minutes. Total: 100 points.
#
# Name: __________________

# %%
# ## 1. The Guest List — 10 points / 10 min
#
# Write a function returning a new list of names with leading/trailing spaces removed and lowercase letters. Preserve order and duplicates; do not mutate the original. Print both lists and verify distinct identities using id(). Expected: ["sarah", "rachel", "leah", "rachel", "sarah", "esther"].

guests = ["  SARAH ", "Rachel", " leah ", "RACHEL ", " Sarah", "Esther"]

# Write your solution, explanation (where required), and tests here.

# %%
# ## 2. The Hidden Message — 15 points / 15 min
#
# Write a function returning an uppercase string made from the first character of each nonempty word. Ignore empty strings; do not mutate the original list. Expected: BELIEVE. Test at least three lists including an empty list.

words = ["bright", "eagle", "lantern", "island", "evening", "valley", "emerald"]

# Write your solution, explanation (where required), and tests here.

# %%
# ## 3. The Search Engine — 15 points / 20 min
#
# Write a function accepting titles and a search term. Return a new list of titles containing the term, case-insensitively. Preserve original capitalization and order; do not mutate the original. Return an empty list if no matches. Test multiple, one and zero matches. For GARDEN expect The Secret Garden, A Garden of Stars, The Midnight Garden.

titles = ["The Secret Garden", "Python Programming", "A Garden of Stars", "Learning Python", "The Midnight Garden"]
term = "GARDEN"

# Write your solution, explanation (where required), and tests here.

# %%
# ## 4. The Vocabulary Investigator — 20 points / 25 min
#
# Write a function accepting a sentence and returning lowercase words appearing exactly once, in original order. Compare case-insensitively; spaces separate words. Exclude all occurrences of repeated words. No dictionaries or sets. Expected: ["hope", "and", "joy"]. Test all unique, all repeated, mixed capitalization and empty string.

sentence = "Hope brings light and light brings joy"

# Write your solution, explanation (where required), and tests here.

# %%
# ## 5. The Mysterious Guest List — 15 points / 20 min
#
# The code should return cleaned names without mutating the original. Debug in Pyzo or IDLE: set a breakpoint inside the function, step through, observe both lists and their IDs, identify the responsible statement, explain the unexpected mutation, repair it, and write assertions verifying contents and distinct identities. Include a brief debugging explanation.

def clean_guests(guests):
    cleaned = guests
    for i in range(len(cleaned)):
        cleaned[i] = cleaned[i].strip().lower()
    return cleaned

original = ["  SARAH", "Rachel  ", " LEAH "]
result = clean_guests(original)
print(original)
print(result)
print(id(original))
print(id(result))

# Write your solution, explanation (where required), and tests here.

# %%
# ## 6. The Word Pattern Investigator — 25 points / 30 min
#
# A palindrome reads the same forward and backward. Write a function returning a new list of palindromes, comparing case-insensitively while preserving original capitalization and order. Ignore empty strings; do not mutate the original. Construct the reversed word using a loop and string operations; no reversed() or reverse slicing. Expected: ["level", "radar", "civic", "Anna"]. Test odd/even lengths, single characters, empty strings, no matches and empty list.

words = ["level", "garden", "radar", "python", "civic", "Anna", "moon"]

# Write your solution, explanation (where required), and tests here.

