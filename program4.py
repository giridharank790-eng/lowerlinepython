import random
def shuffle_string(s: str) -> str:
   words = s.split()
   random.shuffle(words)
   shuffled_string = ' '.join(words)
   return shuffled_string
user_input = "hello this world is rembeered"
result = shuffle_string(user_input)
print(result)
