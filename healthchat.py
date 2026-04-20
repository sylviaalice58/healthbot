import pandas as pd

# load your data into a dataframe
df = pd.read_csv('health_data.csv')

# print(df)

print("Healthbot: Hello! I'm your health assistant. How can I help you today?Ask me anything about your health data.")

while True: 
    # 1.get the user input and store the same it a variavle
    user_text = input("\n You: ").lower()

    # 2. check if the user whats to exit the chat
    # if user_text : "quit"
    if user_text in ["quit", "stop", "exit"]:
        print("Healthbot: Goodbye! Take care of your health.")
        break

    # Create the variable that will store the details structure in the csv file 
    found_answer = False

    # 3. come up with a loop that loops through the enire data frame creted before
    for index,row in df.iterrows():
        # clean up the keyword from the csv row
        keyword_list = str(row['Keywords']).split(',')

        # below we check every every keyword in that given row (keywords)
        for word in keyword_list:
            clean_word = word.strip().lower()
            # print ("this is the clean word:" ,clean_word)

            # if the keyword is inside the user sentence
            if clean_word in user_text:
                print(f"Healthbot: {row['Response']}")
                found_answer = True
                break #stop looking at other keywords

        if found_answer:
            break # stop looking at other answers simce we already found a match

    # 4. if we went through the entire /whole csv file and we never found any match of the keyword we need to desplay a message to the user

    if not found_answer:
        print("Healthbot: I'm sorry, I don't have an answer for that. Can you please rephrase or ask something else?")
                


