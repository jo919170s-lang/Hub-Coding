import pyttsx3

# Initialize text-to-speech engine
engine = pyttsx3.init()

age = int(input("Enter your age: "))

if age >= 18:
    message = "you are allowed to vote because you are 18 and above."
else:
    message = "You are not allowed to vote because you are under 18."

print(message)

# Speak the message
engine.say(message)
engine.runAndWait()
