from fastapi import FastAPI, Request
from dotenv import load_dotenv
import openai
import os
from twilio.twiml.messaging_response import MessagingResponse

load_dotenv()

app = FastAPI()

openai.api_key = os.getenv("OPENAI_API_KEY")

@app.post("/whatsapp")
async def whatsapp_webhook(request: Request):
    form = await request.form()
    user_msg = form["Body"]
    sender = form["From"]

    prompt = f"You are Harish, a polite and friendly software engineer. Reply to: \"{user_msg}\""

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{ "role": "user", "content": prompt }]
    )
    bot_reply = response['choices'][0]['message']['content'].strip()

    twilio_response = MessagingResponse()
    msg = twilio_response.message()
    msg.body(bot_reply)
    
    return str(twilio_response)
