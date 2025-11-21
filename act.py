from google import genai
import config


client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt):
    response=client.models.generate_content( model = "gemini-2.0-flash", contents=prompt)
    return response.text

def silly_prompt():
    print("in this activity, we will lern about Clarit and specificity and info o AI")

    vague_prompt = input("\n Please enter a vagueprompt (e.g. tell me about technology")

    print("\n AI'Your vague prompt: (vague_prompt)")
    vague_reponse = generate_response(vague_prompt)
    print("\n Ai's response to the vague prompt ")
    print(vague_prompt)
    specific_prompt= input("\n Now,make the prompt more specific (e.g. explain how ai works in self driving cars)")

    print(f"\n Your specific prompt: {specific_prompt}")
    specific_response = generate_response(specific_prompt)
    print("\n AI's response to the specific prompt ")
    print(specific_response)

    contexual_prompt = input("\n Now, add context to your specific prompt")
    print(f"\n Your contextual prompt: {contexual_prompt}")
    contextual_response = generate_response(contexual_prompt)
    print("\n AI's response to the contextual prompt ")
    print(contextual_response)

    print("\n __Reflection__")
    print("1. How did the specificity of your prompt affect the AI's response?")
    print("2. How did adding context improve the AI's response?")
    print("3. Why is clarity important when communicating with AI models?")

silly_prompt()