import os
from google import genai
from PIL import Image
from io import BytesIO
client = genai.Client(api_key="AIzaSyAigR6lmupzlnAezOj2q-wqqsV_gEY1ctc")  

def generate_image_from_prompt(prompt: str, output_file="output.png"):
    response = client.models.generate_images(
        model="imagen-3.0-generate-002",
        prompt=prompt
    )

    if response.generated_images:
        img_data = response.generated_images[0].image  # bytes
        img = Image.open(BytesIO(img_data))
        img.save(output_file)
        print(f" Image saved as {output_file}")
    else:
        print(" No image generated.")

if __name__ == "__main__":
    user_prompt = input("Enter your prompt for image generation: ")
    generate_image_from_prompt(user_prompt)

#    AIzaSyAigR6lmupzlnAezOj2q-wqqsV_gEY1ctc