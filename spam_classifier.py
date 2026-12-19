# Import pandas to read and work with the CSV file
import pandas as pd

# Import CountVectorizer to change text into numbers
from sklearn.feature_extraction.text import CountVectorizer

# Import train_test_split to split data into training and testing parts
from sklearn.model_selection import train_test_split

# Import MultinomialNB, a simple algorithm for text classification
from sklearn.naive_bayes import MultinomialNB

# Import accuracy_score to check how well the model works
from sklearn.metrics import accuracy_score

# Read the CSV file that contains email messages and labels
data = pd.read_csv("emails.csv")

# X holds the email text (the input)
X = data["text"]

# y holds the label: spam or ham (the answer)
y = data["label"]

# Create a tool to change email text into numbers
vectorizer = CountVectorizer()

# Change all email text into numbers so the computer can understand it
X_numbers = vectorizer.fit_transform(X)

# Split the data: 80% for training and 20% for testing
X_train, X_test, y_train, y_test = train_test_split(X_numbers, y, test_size=0.2, random_state=42)

# Create the Naive Bayes model
model = MultinomialNB()

# Train the model using the training data
model.fit(X_train, y_train)

# Make predictions on the test data
predictions = model.predict(X_test)

# Calculate the accuracy of the model
accuracy = accuracy_score(y_test, predictions)

# Print the accuracy so we can see how well the model works
print("Model Accuracy:", accuracy)

while True:

    user_email = input("Enter an email message (or type exit): ")

    if user_email == "exit":
        break

    user_email_numbers = vectorizer.transform([user_email])

    result = model.predict(user_email_numbers)

    print("This email is:", result[0])