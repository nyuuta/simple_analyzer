from simple_analyzer.analyzer import Analyzer
import random
import time

print("loop started")

with open("config/config.txt", "r") as f :
   first_line =  f.readline()
   interval = int(first_line.split("=")[1])
   second_line = f.readline()
   sequence_length = int(second_line.split("=")[1])
   print(interval, sequence_length)

analyzer = Analyzer()

while True :
    num = random.randint(1, 100)
    analyzer.add_number(num)
    if len(analyzer.numbers) > sequence_length :
        analyzer.numbers.pop(0)
    print("Numbers:", analyzer.numbers)
    print("Even count:", analyzer.even_count())
    print("Odd count:", analyzer.odd_count())
    print("Highest number:", analyzer.highest_number())
    print("Increasing pairs:", analyzer.increasing_pairs())
    
    current_seconds = time.localtime().tm_sec
    if len(analyzer.numbers) >= sequence_length and current_seconds == 0 :
        print("Stopping loop: reached sequence_length and full minute.")
        break

    time.sleep(interval)
