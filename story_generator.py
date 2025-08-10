# story_generator.py
from transformers import GPT2LMHeadModel, GPT2Tokenizer
import torch

model_path = "./gpt2"
tokenizer = GPT2Tokenizer.from_pretrained(model_path)
model = GPT2LMHeadModel.from_pretrained(model_path)
model.eval()

def generate_story(beginning, middle, ending, genres):
    genre_text = ', '.join(genres) if isinstance(genres, list) else genres
    prompt = f"Genre: {genre_text}\nBeginning: {beginning}\nMiddle: {middle}\nEnding (optional): {ending}\nStory: "

    inputs = tokenizer.encode(prompt, return_tensors="pt", max_length=512, truncation=True)
    outputs = model.generate(inputs, max_length=500, do_sample=True, temperature=0.9, top_k=50, top_p=0.95)

    story = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return story[len(prompt):].strip()
