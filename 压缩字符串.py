from collections import Counter
def condense_string(string):
  char_count = {}
  for char in string:
    counter = Counter(string)    
    char_count[char] = counter[char]
  if len(string) == len(set(string)):
    print("NO")
  else:
    condensed = ""
    for char in sorted(char_count.keys()):
      if char_count[char] == 1:
        condensed += f"{char}"
      else:
        condensed += f"{char}{char_count[char]}"

    print(condensed)

  
condense_string(input())
  