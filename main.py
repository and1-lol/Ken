import math
import json
from bs4 import BeautifulSoup
import requests
import string

letters = {
  " ": 41,
  "a": 1,
  "b": 2,
  "c": 3,
  "d": 4,
  "e": 5,
  "f": 6,
  "g": 7,
  "h": 8,
  "i": 9,
  "j": 10,
  "k": 11,
  "l": 12,
  "m": 13,
  "n": 14,
  "o": 15,
  "p": 16,
  "q": 17,
  "r": 18,
  "s": 19,
  "t": 20,
  "u": 21,
  "v": 22,
  "w": 23,
  "x": 24,
  "y": 25,
  "z": 26,
  ".": 27,
  "?": 28,
  "!": 29,
  ",": 30,
  "1": 31,
  "2": 32,
  "3": 33,
  "4": 34,
  "5": 35,
  "6": 36,
  "7": 37,
  "8": 38,
  "9": 39,
  "0": 40,
  ".": 41,
  ",": 42,
  "[": 43,
  "]": 44,
  ":": 45,
  ";": 46,
}

weight = ([0,0,0,0,0,0], #All the same
          [-2,-4.7,-0.4,5.3,1.1,0.5],
          [0,0,0,0,0,0],
          [0,0,0,0,0,0])

weights2 = [0,0,0,0,0,0]

bias = 0

def ask():
  ignore = ["what", "is", "a", "an", "are", "how", "why", "how", "when"]
  #Turn the query into a list 1
  print("Ken: Search Anything")

  query = input("Search: ").lower()
  process = query.translate(str.maketrans('', '',string.punctuation))

  priority = priorities(process)
  request = priority

  result = search(priority)

  if result == None:
    print("Answer: No Results")
  else:
    code = parse(result)
    for i in range(4):
      phrase = network(code, weight[i])

    construct(phrase, request)

def parse(result):
  #parse results with network() 3
  word_list = result
  code = []

  for b in word_list:
   bit = 0
   for a in b:
    if a in letters:
      bit += letters[a]
    else:
      pass
   tuple = b, bit
   code.append(tuple)

  return code

def search(subheading):
  #search wikipedia 2
  url = f'https://en.wikipedia.org/api/rest_v1/page/summary/{subheading}'

  headers = {
   'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
   'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
   'Accept-Language': 'en-US,en;q=0.9',
   'Connection': 'keep-alive',
   'Upgrade-Insecure-Requests': '1',
   'Cache-Control': 'max-age=0',
   'Referer': 'https://www.google.com/',
   'Accept-Encoding': 'gzip, deflate, br',
   'DNT': '1',
   'Sec-Fetch-Dest': 'document',
   'Sec-Fetch-Mode': 'navigate',
   'Sec-Fetch-Site': 'cross-site',
   'Sec-Fetch-User': '?1',
   'Sec-Ch-Ua': '"Chromium";v="124", "Google Chrome";v="124", "Not-A;Brand";v="99"',
   'Sec-Ch-Ua-Mobile': '?0',
   'Sec-Ch-Ua-Platform': '"Windows"',
   'Priority': 'u=0, i'
 }

  try:
     session = requests.Session()
     response = session.get(url, headers=headers, timeout=10)
     response.raise_for_status()
     print("!Connected!")

     data = response.json()
     result = data.get("extract")

     print("Pull:", result)

     code = []
     if not isinstance(result, list):
      word_list = result.split()
     else:
      word_list = result

     return word_list

  except Exception as e:
   print(f"Error: {e}")
   return None

def construct(phrase, request):
  #construct a response 4
  if phrase:
    if phrase[0] == request:
      del phrase[0]
  answer = " ".join(phrase)
  print("Answer:", request, answer)

def network(code, wei_neu):
  #evaluate encoded data 3a
  word_pass = []
  iter = 0
  for c, d in code:
    if iter > 5 or iter < 0:
      iter = 0
    weight_i = wei_neu[iter]
    value = neuron(d, weight_i)
    if value >= 0.8:
      word_pass.append(c)
    iter += 1

  return word_pass

def priorities(inq):
  iter = 0
  winner = 0
  victor = None
  ignore = ["what", "is", "a", "an", "are", "how", "why", "how", "when"]
  
  inq3 = []
  if not isinstance(inq, list):
    inq2 = inq.split()
    for l in inq2:
      if l in ignore:
        continue
      else:
        inq3.append(l)

  else:
    inq3 = result

  query_bits = parse(inq3)

  for e, f in query_bits:
    if iter > 5 or iter < 0:
      iter = 0
    weight_f = weights2[iter]
    value = neuron(f, weight_f)
    if value > winner:
      winner = value
      victor = e
    iter += 1

  return victor

def neuron(input, weightA):
  #Calculate a Sigmoid for the value entered
  print(input)
  output = input * weightA
  weight_result = 1 / ((2.7182818285 ** (output * -1)) + 1)
  weight_result += bias

  return weight_result

ask()
