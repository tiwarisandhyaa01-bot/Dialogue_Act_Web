Title - Dialogue Act Classification Web App

Description - This is a Flask-based web application that classifies customer messages into dialogue act categories such as greeting, question, complaint, request, and closing. The app uses a Naive Bayes classifier trained on a custom dataset of customer messages.

Features -

Predicts the intent of customer messages in real-time.
Pre-trained Naive Bayes model for fast predictions.
Interactive example buttons for quick testing.
Dark mode toggle for better visual experience.
Responsive and clean UI using CSS.

Project Structure -

dialogue_act_web/
│
├── app.py # Flask application
├── main.py # Script to train and save model
├── large_data.csv # Dataset for training
├── model.pkl # Trained model
├── vectorizer.pkl # Saved vectorizer
├── templates/
│ └── index.html # HTML template
├── static/
│ └── style.css # CSS styling
├── requirements.txt # Python dependencies
└── readme.txt # Project documentation

Installation -

1. Clone the repository:
   git clone <your-repo-url>
   cd dialogue_act_web

2. Create a virtual environment (recommended):
   python -m venv venv
   source venv/bin/activate # Linux/Mac
   venv\Scripts\activate # Windows

3. Install dependencies:
   pip install -r requirements.txt

4. Train the model (optional if model.pkl exists):
   python main.py

Usage - 

1. Run the Flask app:
python app.py

2. Open your browser and visit:
http://127.0.0.1:5000/

3. Use the app:
Enter a customer message in the input box.
Click Predict to see the dialogue act.
Use example buttons to quickly test common messages.
Toggle Dark Mode using the 🌙 / ☀️ button.

Dataset -

The dataset large_data.csv contains customer messages with labels like:

text label
"Please cancel my order"   request
"Hello there"	           greeting
"Where is my order?"	   question
"Thanks a lot"	           closing
"My product is damaged"    complaint

You can expand the dataset using dataset_expansion.py or add your own messages.

Dependencies - 

Flask
pandas
scikit-learn
joblib
nlpaug
nltk

All dependencies are listed in requirements.txt.

Deployment -

You can deploy this app on platforms like Render, Heroku, or PythonAnywhere.
Steps:

Push your project to GitHub.
Connect your repo to the platform.
Set Python version (>=3.11 recommended) and install requirements.txt.
Run app.py as the startup command.

License -

This project is open-source and free to use for learning and experimentation.
