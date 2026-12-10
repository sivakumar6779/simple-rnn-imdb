IMDB Movie Review Sentiment Analysis
A web application that uses a Simple Recurrent Neural Network (Simple RNN) to classify an IMDB movie review as positive or negative. Users enter a review in the Streamlit interface and receive a sentiment label along with the model's positive-class prediction score.
Live Demo
Streamlit app:https://simple-rnn-imdb-i49t6gycvurccybeqea6qp.streamlit.app/
GitHub Repository:https://github.com/sivakumar6779/simple-rnn-imdb
Features
- Accepts a movie review as text input.
- Preprocesses review text using the IMDB word index.
- Converts words to integer tokens and pads the sequence to 500 tokens.
- Loads a trained Simple RNN model from simple_rnn_imdb.h5.
- Predicts positive or negative sentiment using a 0.5 threshold.
- Displays the positive-class prediction score.
- Runs as a web app using Streamlit.
Technologies Used
- Python 3.11
- TensorFlow 2.15.0 / Keras
- NumPy
- Streamlit
- IMDB dataset word index
Project Structure
simple-rnn-im/
├── main.py                 # Streamlit application
├── simple_rnn_imdb.h5      # Trained Simple RNN model
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── .gitignore              # Files excluded from Git
The model file must be present at the path expected by main.py. In this project, the application loads simple_rnn_imdb.h5 from the repository's root directory.
Installation and Local Setup
1. Clone the repository
git clone https://github.com/sivakumar6779/simple-rnn-im.git
cd simple-rnn-im
2. Create and activate a Python 3.11 environment
Windows (Command Prompt):
py -3.11 -m venv venv
venv\Scripts\activate
macOS / Linux:
python3.11 -m venv venv
source venv/bin/activate
3. Install dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Use these compatible dependency versions in requirements.txt for the Python 3.11 deployment environment:
streamlit
tensorflow==2.15.0
numpy==1.26.4
4. Run the app
streamlit run main.py
Streamlit will print a local address, usually http://localhost:8501, which you can open in your browser.
How It Works
1. The app loads the trained model from simple_rnn_imdb.h5.
2. It loads the IMDB dataset's word index using tensorflow.keras.datasets.imdb.
3. The review is converted to lowercase word tokens and mapped to IMDB integer IDs. Unknown or out-of-vocabulary words use the unknown-token ID.
4. The encoded review is padded or truncated to 500 tokens.
5. The model predicts a score between 0 and 1.
6. A score of 0.5 or higher is displayed as Positive; a score below 0.5 is displayed as Negative.
The displayed score is the model's positive-class output. It should not be interpreted as a guaranteed measure of correctness.
Deployment on Streamlit Community Cloud
1. Push the project files to the main branch of this GitHub repository.
2. Open Streamlit Community Cloud.
3. Create or open the app connected to this repository.
4. Set the repository to sivakumar6779/simple-rnn-im, branch to main, and main file path to main.py.
5. For the TensorFlow 2.15.0 setup, select Python 3.11 in the app's deployment settings.
6. Deploy the app. Once it starts successfully, copy the app address from your browser's address bar and add it to the Live Demo section above.
Example Reviews to Test
Positive example:
This movie was fantastic. The acting was excellent and the story kept me interested throughout.

Negative example:
The movie was boring and disappointing. The acting was poor and the story was predictable.

Predictions can vary; these are test examples, not guaranteed outputs.
Important Notes
- Keep main.py, requirements.txt, and simple_rnn_imdb.h5 in the repository root unless you update the file paths in the code.
- Do not upload your virtual environment (venv/), cache folders, credentials, or secret files.
- GitHub blocks ordinary Git files larger than 100 MB. If the .h5 model exceeds that size, use Git Large File Storage (Git LFS) or another model-hosting option rather than committing it as a normal file.
- The model is required for the app to make predictions.
Author
Project repository: https://github.com/sivakumar6779/simple-rnn-im
