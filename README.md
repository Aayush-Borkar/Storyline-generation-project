📌 Overview
This project generates complete movie storylines based on:
A beginning provided by the user
One or more specific scenes to include
An optional ending
The system blends the input with elements from existing movie plots to produce a coherent storyline. Users can also:
Select a genre
Export the generated story as a PDF

It is built using:
Hugging Face GPT-2 (local model)
Gradio for user-friendly UI
Python for backend logic

🚀 Features
Customizable Story Input: Start, specific scenes, and optional ending.
Genre Selection: Tailor the tone and setting of the story.
PDF Export: Save your generated storyline for offline use.
Local Model Execution: No internet required for generation once the model is downloaded.

Interactive Gradio Interface: Simple and responsive UI.

🛠️ Tech Stack
Python 3.9+
Hugging Face Transformers (gpt2)
Gradio (for UI)
PyPDF2 / FPDF (for PDF export)
Torch (for model execution)

📂 Project Structure
bash
movie_storyline_generator/
│
├── app.py                  # Main Gradio application
├── model/                  # Local GPT-2 model files
├── utils/
│   ├── story_generator.py   # Functions to process user inputs and generate story
│   ├── pdf_exporter.py      # PDF creation logic
│
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── sample_output.pdf        # Example generated PDF
⚙️ Installation & Setup
Clone the Repository

bash
git clone https://github.com/your-username/movie-storyline-generator.git
cd movie-storyline-generator
Create a Virtual Environment

bash
python -m venv venv
source venv/bin/activate     # Mac/Linux
venv\Scripts\activate        # Windows
Install Dependencies

bash
pip install -r requirements.txt
Download GPT-2 Model

python
from transformers import GPT2LMHeadModel, GPT2Tokenizer
GPT2LMHeadModel.from_pretrained("gpt2", cache_dir="./model")
GPT2Tokenizer.from_pretrained("gpt2", cache_dir="./model")


▶️ Usage
Run the application:
bash
python app.py
Then open the link in your browser (Gradio will display it in the console).

🖥️ How It Works
User Input: Beginning, specific scenes, and optional ending.
Genre Modifier: Adjusts tone & vocabulary based on selected genre.
GPT-2 Generation: Model generates a storyline using fine-tuned prompts.
Post-Processing: Cleans up text for coherence.
Export: Storyline can be saved as PDF.
📸 Example Output
Input
Beginning: "A young detective moves to a quiet seaside town."
Scene: "A mysterious letter arrives at their doorstep."
Ending: "The truth changes everything."
Genre: Mystery

Generated Storyline

"A young detective moves to a quiet seaside town, eager for peace.
But that peace is shattered when a mysterious letter arrives at their doorstep.
Each clue takes them deeper into the town’s dark history, until a shocking truth
emerges—one that changes everything they thought they knew about themselves."
