questions = [
    ["Who is Shah Rukh Khan" , "Kitchen" , "Fooder" , "Celebrity", "Actor" , 4],
    ["What is the most famous crickiter of pakistan" , "Imran Khan" , "Mohammad Ali" ,"Shah Rukh Khan","Saurabh Kumar", 1],
    ["Who is the best actor in the world" , "Rajkumar Hirani" , "Brad Pitt" , "Jim Carrey" , "Robert De Niro",2],
    ["Which is the best quality of life country in world" , "Canada" ,"China" ,"USA","Germany" , 1],
    ["What is the capital of Australia?", "Sydney", "Melbourne", "Canberra", "Perth", 3],
    ["Which planet is known as the Red Planet?", "Venus", "Jupiter", "Mars", "Saturn", 3],
    ["Who painted the Mona Lisa?", "Vincent van Gogh", "Pablo Picasso", "Leonardo da Vinci", "Michelangelo", 3],
    ["What is the chemical symbol for gold?", "Go", "Gd", "Au", "Ag", 3],
    ["In which year did the World Wide Web (WWW) become publicly available?", "1985", "1991", "1995", "2000", 2],
    ["Which sport is associated with the Wimbledon Championship?", "Golf", "Tennis", "Cricket", "Football", 2],
    ["Who wrote the play 'Romeo and Juliet'?", "Charles Dickens", "William Shakespeare", "Jane Austen", "George Orwell", 2],
    ["What is the largest mammal in the world?", "African Elephant", "Blue Whale", "Giraffe", "Hippopotamus", 2],
    ["Which is the smallest country in the world?", "Monaco", "Maldives", "Vatican City", "San Marino", 3],
    ["What is the main ingredient in traditional hummus?", "Lentils", "Chickpeas", "Black Beans", "Potato", 2],
    ["Which element has the atomic number 1?", "Oxygen", "Helium", "Carbon", "Hydrogen", 4],
    ["Who was the first woman to win a Nobel Prize?", "Marie Curie", "Rosa Parks", "Florence Nightingale", "Ada Lovelace", 1],
    ["Which language is the most spoken worldwide by native speakers?", "English", "Spanish", "Hindi", "Mandarin Chinese", 4],
    ["What is the currency of Japan?", "Yuan", "Won", "Yen", "Ringgit", 3],
    ["Which movie won the Academy Award for Best Picture in 2020?", "1917", "Joker", "Parasite", "The Irishman", 3]

    ]

prizes = [10 , 20 , 30 , 40 , 50 , 60 , 70 , 80 , 90 , 100 , 110 , 120 , 130 , 140 , 150 , 160 , 170 , 180 , 190 ]
# sum = 0
total_prizes = 0
i = 0
for question in questions:
    print(question[0])
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")


    # Checker whether the answer is correct or not 
    a = int(input("Enter your choice . \n 1 for a\n 2 for b\n 3 for c\n 4 for d\n"))
    if(a == question[5]):
        print("Your answer is correct")
        total_prizes += prizes[i]
        print(f"You won {prizes[i]}")
        i += 1
    else:
        print("Your answer is wrong")
        print("Better Luck Next Time")    
        break   
 