
print("==============================")
print("       MIJN EIGEN AI")
print("==============================")

naam = input("Hallo! Hoe heet jij? ")

print("Leuk je te ontmoeten,", naam)
print("Ik ben jouw eerste chatbot!")
print("Typ 'stop' als je wilt stoppen.")

while True:
    vraag = input("\nJij: ")

    if vraag.lower() == "stop":
        print("AI: Tot de volgende keer!")
        break

    elif "hallo" in vraag.lower():
        print("AI: Hallo! Hoe gaat het met je?")

    elif "hoe gaat het" in vraag.lower():
        print("AI: Met mij gaat het goed!")

    elif "wie ben jij" in vraag.lower():
        print("AI: Ik ben jouw zelfgebouwde chatbot!")

    elif "wat is ai" in vraag.lower():
        print("AI: AI betekent kunstmatige intelligentie.")

    else:
        print("AI: Dat moet ik nog leren!")
