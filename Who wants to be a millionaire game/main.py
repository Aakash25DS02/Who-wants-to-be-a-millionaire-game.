questions =[
            ["who is shah rukh khan?", "WWE Wrestler", "Astronaut", "Indian Actor", "Cricketer", 3],
            ["what is the capital of France?", "Berlin", "Madrid", "Paris", "Rome", 3],
            ["what is the largest planet in our solar system?", "Earth", "Jupiter", "Mars", "Saturn", 2],
            ["Why is the sky blue?", "Because of the ocean", "Due to pollution", "Rayleigh scattering", "Because of clouds", 3],
            ["what is the boiling point of water?", "100 degrees Celsius", "0 degrees Celsius", "50 degrees Celsius", "200 degrees Celsius", 1],
            ["when was the first moon landing?", "1969", "1972", "1955", "1980", 1],
            ["what is the smallest country in the world?", "Vatican City", "Monaco", "Nauru", "San Marino", 1],
            ["Largest ocean in the world?", "Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean", 4],
            ["Smallest continent in the world?", "Australia", "Europe", "Antarctica", "South America",1],
]

prizes = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000]

for question in questions:
    i = 0
    print(question[0])
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")
    
    #check weather the answer is correct or not
    a=int(input("Enter your answer (1-4): "))
    if(question[5]==a):
        print("Correct answer!")
    else:
        print(f"Incorrect,The correct answer is: {question[5]}")
        print("better luck next time!")
        break
    
    print("you won {prizes[i]} rupees")
    i +=1
    