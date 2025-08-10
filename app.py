# app.py
import gradio as gr
from story_generator import generate_story
from pdf_exporter import save_story_as_pdf
from audio_narrator import convert_story_to_audio, get_supported_languages
from history_manager import save_story_to_history


def create_story_with_assets(beginning, middle, ending, genres, language):
    story = generate_story(beginning, middle, ending, genres)
    pdf_path = save_story_as_pdf(story)
    audio_path = convert_story_to_audio(story, language)
    save_story_to_history(beginning, middle, ending, genres, story)
    return story, pdf_path, audio_path

with gr.Blocks() as demo:
    gr.Markdown("# 🎮 GenAI Movie Plot Generator with GPT-2")

    with gr.Row():
        beginning = gr.Textbox(label="Beginning", placeholder="Describe the beginning scene...")
        middle = gr.Textbox(label="Middle", placeholder="Describe the middle scene...")
        ending = gr.Textbox(label="Ending (Optional)", placeholder="Describe the ending scene (optional)...")

    genres = gr.CheckboxGroup(
        label="Select Genres",
        choices=["Action", "Drama", "Comedy", "Sci-Fi", "Horror", "Adventure", "Romance"]
    )

    language = gr.Dropdown(
        label="Narration Language",
        choices=get_supported_languages(),
        value="English"
    )

    with gr.Row():
        generate_button = gr.Button("Generate Story 🎥")

    story_output = gr.Textbox(label="Generated Story", lines=20)
    pdf_output = gr.File(label="Download PDF")
    audio_output = gr.Audio(label="Audio Narration")

    generate_button.click(
        fn=create_story_with_assets,
        inputs=[beginning, middle, ending, genres, language],
        outputs=[story_output, pdf_output, audio_output]
    )

if __name__ == "__main__":
    demo.launch()
