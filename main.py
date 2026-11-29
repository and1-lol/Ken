import math
from bs4 import BeautifulSoup
import requests
import string
import textwrap

letters = {
  " ": 0,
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

weights = ([11.20244618592803, -0.0, -0.4746942267589965, -0.03793052935568949, 19.746379657878233, -2.5317025428157947], #Weight 0.  Total 24
          [0.23576116326679217, -0.06800051791607709, 0.3075813992538169, -0.034256205629163074, 0.2723861585135233, -0.13459072974464398], #1
          [-7, 4, 9, -2, 0, 6],
          [3, -9, 1, 8, -4, 5],
          [-1, 7, -6, 2, 10, -8],
          [5, -3, 0, -10, 4, 2],
          [8, 1, -5, 6, -9, 3],
          [-4, 9, -2, 7, 1, -6],
          [2, -8, 10, -1, 5, 0],
          [-10, 6, 3, -7, 8, -3],
          [4, -5, 9, 0, -2, 7], #10
          [-6, 2, -9, 4, 1, 10],
          [7, -1, 5, -8, 3, -4],
          [0, 10, -3, 6, -5, 2],
          [-9, 3, 8, -4, 7, -1],
          [6, -7, 2, 9, -10, 4],
          [-2, 5, -8, 1, 6, -5],
          [9, -4, 7, -3, 0, 8],
          [-8, 1, -6, 10, -2, 5],
          [3, -10, 4, -5, 9, -7],
          [-5, 8, -1, 3, -6, 10], #20
          [1, -6, 6, -9, 2, -3],
          [10, -2, 3, 5, -7, 1],
          [-3, 7, -10, 2, 4, -8],
          [6, -9, 0, 8, -1, 4], #24
           )
weight2 = ([-0.7158520782474636, 4.699997746569741, -0.907501930398285, -3.7, -0.9073912373828361, -4.1],
           [0, 0, 0, 0, 0, 0 ])#is placeholder

bias = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
bias2 = [-1.6309163775163666]

def ask():
  ignore = ["what", "is", "a", "an", "are", "how", "why", "how", "when"]
  #Turn the query into a list 1

  query = input("Search: ").lower()

  punctuation_without_math = string.punctuation.translate(str.maketrans('', '','+-x/*'))
  process = query.translate(str.maketrans('', '', punctuation_without_math))

  math_case = process.split()
  priority, skip = priorities(process, math_case)

  if skip is not True:
    result = search(priority)
  else:
    result = priority

  chunks = textwrap.wrap(result, width=100)
  return f"Ken (Wikipedia): {result}"

def parse(result):
  #parse results with network() 3
  word_list = result
  code = []

  count = 0
  for b in word_list:
   bit = 0
   for a in b:
    if a in letters:
      bit += letters[a]
    else:
      pass
    count += 1
   bit = bit / count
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

     data = response.json()
     result = data.get("extract")

     return result

  except Exception as e:
   return "Result Not Found"

def priorities(inq, math):
  iter = 0
  winner = 0
  victor = None
  ignore = ["what", "is", "a", "an", "are", "how", "why", "how", "when", "the", "to", "where"]

  inq3 = []
  if not isinstance(inq, list):
    inq2 = inq.split()
    for l in inq2:
      if l in ignore:
        continue
      else:
        inq3.append(l)

  else:
    inq3 = inq

  query_bits = parse(inq3)

  think = []
  for a in inq3:
   if len(a) > 1:
    for z in a:
      think.append(z)
   else:
    think.append(a)

  for a in think:
    if a in letters:
      nu = letters[a]
      if nu > 29 and nu < 41:
        noe = weight2[0]
        bi2 = bias2[0]
        input = query_bits[0]
        input = input[1]
        eval = neuron(input, noe, bi2)

        if eval > 0.6:
         try:
          if "+" in inq3:
            answer = int(math[0]) + int(math[2])
          elif "-" in inq3:
            answer = int(math[0]) - int(math[2])
          elif "*" in inq3:
            answer = int(math[0]) * int(math[2])
          elif "/" in inq3:
            answer = int(math[0]) / int(math[2])
          else:
            break

          answer = f"{answer}"
          return answer, True
         except Exception as e:
          print(e)
        else:
          break
      else:
         break

  iter = 1
  layer1 = []
  for e, f in query_bits: #Opening layer
    wei = weights[0]
    bi = bias[0]
    output = neuron(f, wei, bi)

    tup = e, output
    layer1.append(tup)

  sort = sorted(layer1, key=lambda x: x[1])[:6]

  layer2 = []
  for g, h in sort: #Second Layer + Evaluation for the group
    individ = []
    for _ in range(2):
      wei = weights[iter]
      bi = bias[iter]
      individ_ = neuron(h, wei, bi)
      individ.append(individ_)
      iter += 1

    de = 0
    for j in individ:
      if j > de:
        de = j

    tup2 = g, de
    layer2.append(tup2)

  iter = 13
  layer3 = []
  for i, j in layer2: #Layer 3
    wei = weights[iter]
    bi = bias[iter]
    output2 = neuron(j, wei, bi)

    tup3 = i, output2
    layer3.append(tup3)
    iter += 1

  iter = 19
  victor_n = 0
  dataset = []
  for k, l in layer3: #Layer 4 Evalutation    SET UP FOR EXPANSION FUNCTION: layer(tuplelist)
    wei = weights[iter]
    bi = bias[iter]
    output3 = neuron(l, wei, bi)
    iter += 1
    tup4 = k, output3
    dataset.append(tup4)
    if output3 > victor_n:
      victor_n = output3
      victor = k

  return victor, False

def neuron(input, weightB, bias):
  #Calculate a Sigmoid for the value entered
  weight_result = 0
  for weightA in weightB:
    output = input * weightA
    output += bias
    weight_result += 1 / ((2.7182818285 ** (output * -1)) + 1)

  return weight_result
