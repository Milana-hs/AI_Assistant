import speech_recognition as sr
import google.generativeai as genai

# Initialize Gemini
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel('gemini-pro')

def listen_and_respond():
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    
    with microphone as source:
        print("Adjusting for ambient noise...")
        recognizer.adjust_for_ambient_noise(source)
        print("Listening... (speak now)")
        
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            print("Processing your speech...")
            
            # Use Google Web Speech API (free)
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            
            # Get Gemini response
            response = model.generate_content(text)
            print(f"Assistant: {response.text}")
            
        except sr.WaitTimeoutError:
            print("Listening timed out")
        except sr.UnknownValueError:
            print("Could not understand audio")
        except Exception as e:
            print(f"Error: {e}")

while True:
    listen_and_respond()
    if input("Continue? (y/n): ").lower() != 'y':
        break