from openai import OpenAI, OpenAIError
import os
from PIL import Image
from dotenv import load_dotenv
import base64

# Load environment variables from .env file
load_dotenv()

# SECURITY: Validate API key is present
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable is required. Please set it in your .env file.")

client = OpenAI(api_key=api_key)
model = os.getenv('OPENAI_IMAGE_MODEL', 'gpt-image-2.5-flare-2026-09-08')


try:
    # Create an image by using the image generation API
    generation_response = client.images.generate(
        model=model,
        prompt='Bunny on horse, holding a lollipop, on a foggy meadow where it grows daffodils',    # Enter your prompt text here
        size='1024x1024',
        quality='medium',
        output_format='png',
        n=1
    )
    # Set the directory for the stored image
    image_dir = os.path.join(os.curdir, 'images')

    # If the directory doesn't exist, create it
    if not os.path.isdir(image_dir):
        os.mkdir(image_dir)

    # Initialize the image path (note the filetype should be png)
    image_path = os.path.join(image_dir, 'generated-image.png')

    # Retrieve the generated image
    print(generation_response)

    # gpt-image models return the image as base64 (b64_json), not a URL
    generated_image = base64.b64decode(generation_response.data[0].b64_json)

    with open(image_path, "wb") as image_file:
        image_file.write(generated_image)

    # Display the image in the default image viewer
    image = Image.open(image_path)
    image.show()

    # GPT Image uses edits, not the retired DALL-E variations endpoint.
    with open(image_path, "rb") as source_image:
        response = client.images.edit(
            model=model,
            image=source_image,
            prompt="Keep the scene, but give the bunny a red scarf.",
            n=1,
            size="1024x1024",
            quality="medium",
            output_format="png",
        )
    edited_image = base64.b64decode(response.data[0].b64_json)
    with open(os.path.join(image_dir, "edited-image.png"), "wb") as image_file:
        image_file.write(edited_image)

# SECURITY: Catch specific OpenAI exceptions
except OpenAIError as err:
    print(f"OpenAI API error: {err}")