# Email Spam Classifier (Ham or Spam)

This is a simple Python project that uses Machine Learning to classify an email as **spam** or **ham** (not spam).

## Files in this project

- `spam_classifier.py` - The main Python program.
- `emails.csv` - A small dataset with example emails and labels (`spam` or `ham`).
- `requirements.txt` - The list of Python packages needed.
- `README.md` - This file with instructions.

## What the program does

1. Reads email data from `emails.csv`.
2. Converts email text into numbers using `CountVectorizer`.
3. Splits the data into training and testing parts.
4. Trains a `MultinomialNB` (Naive Bayes) model.
5. Shows the model accuracy.
6. Asks you to type an email and tells you if it is spam or ham.

## Requirements

- Python 3 installed on your computer.
- VS Code installed (recommended).

## How to run in VS Code

1. **Open the project folder**
   - Open VS Code.
   - Click **File** > **Open Folder...**
   - Select the folder that contains these project files.

2. **Open the terminal in VS Code**
   - Click **Terminal** > **New Terminal**.

3. **Install the required packages**
   - In the terminal, type this command and press Enter:
     ```bash
     pip install -r requirements.txt
     ```

4. **Run the program**
   - In the terminal, type this command and press Enter:
     ```bash
     python spam_classifier.py
     ```

5. **Use the program**
   - The program will show the model accuracy.
   - Then it will ask: `Enter an email message:`
   - Type any email text and press Enter.
   - The program will display whether the email is **spam** or **ham**.

## Example

```
Model Accuracy: 1.0
Enter an email message: Win a free prize now
This email is: spam
```

## Notes

- Make sure `emails.csv` and `spam_classifier.py` are in the same folder.
- Run the `python spam_classifier.py` command from that same folder.
