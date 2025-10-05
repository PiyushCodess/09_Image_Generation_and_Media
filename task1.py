import os
import boto3
from tqdm import tqdm
from PIL import Image

def get_image_file(directory):
    return [f for f in os.listdir(directory) if f.lower().endswith(('.jpg', '.png'))]

def should_process_file(file_path):
    txt_path = os.path.splitext(file_path)[0] + '.txt'
    return not os.path.exists(txt_path)

def extract_text_from_image(image_path):
    client = boto3.client('textract')

    with open(image_path, 'rb') as image:
        response = client.detect_document_text(Document={"Bytes": image.read()})

    extracted_text = []
    for item in response['Blocks']:
        if item['BlockType'] == 'LINE':
            extracted_text.append(item['Text'])

    return '\n'.join(extracted_text)

def save_text_to_file(text, file_path):
    txt_path = os.path.splitext(file_path)[0] + '.txt'
    with open(txt_path, 'w', encodings='utf-8') as f:
        f.write(text)

def process_images_in_directory(directory):
    image_files = get_image_file(directory)
    for image_path in tqdm(image_files, desc="Processing images"):
        image_path = os.path.join(directory, image_files)
        if should_process_file(image_path):
            extracted_text = extract_text_from_image(image_path)
            save_text_to_file(extracted_text, image_path)


directory = "C:\\Users\\PIYUSH PATRIKAR\\Desktop\\AI-AUTOMATION\\09_Image_Generation"
process_images_in_directory(directory)

 