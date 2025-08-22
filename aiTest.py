import google.generativeai as genai
genai.configure(api_key="AIzaSyDvQPxWWAyFKYKtiWR5ZrQoK793dOx96k0")


def generateAIResponse(prompt):
    try:
        model_name= "gemini-1.5-flash"
        model = genai.GenerativeModel(model_name=model_name)
        response = model.generate_content(prompt)
        return response.text if response else None
    except Exception as e:
        print(f"[ERROR] Failed to generate AI response: {e}")
        return None

# Example usage
if __name__ == "__main__":
    prompt = "Explain how AI works, in 10 words"
    ai_response = generateAIResponse(prompt)
    
    if ai_response:
        print("\n[AI Response]: ", ai_response)
    else:
        print("\n[ERROR] : No response received from the AI model.")



"""

give me a system prompt for


context:
"""""

this is a maid hireing webapp (mobile and desktop view ), 
created using django, tailwind css, sqlite, pythonanywhere,

# maid side:
where the maid 
- create their profile , 
- upload various profile verification details like addhar card, etc.
- then the admin will auto verify the profile (if addhar data in our database) or manually verify the profile 
- maid setup the services they want to provide
- then the maid is read to get hired by the clients


# client side:
- create their profile 
- upload various profile verification details like addhar card, etc.
- then the admin will auto verify the profile (if addhar data in our database) or manually verify the profile 
- then the client is read to hire a maid 
- he can view the maid profile their services , etc 
- then he make a request to book that maid for his services
- at maid side, if accept the request then request status changes to accepted and when the maid arrives to start work at client location then maid verify herself by entering the otp of the client and then maid can start working
- after ward client will pay the amount using debit card (for payment we have strip payment wall in test mode)
- then the after successfully doing the payment a transaction record will be created in our database.





"""""

"""