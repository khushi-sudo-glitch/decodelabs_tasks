# Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pandas as pd


# Step 1: Load Dataset

iris = load_iris()

# Features and labels
X = iris.data
y = iris.target

# Convert to DataFrame for better understanding
df = pd.DataFrame(X, columns=iris.feature_names)
df["Species"] = y

print("First 5 Rows of Dataset:\n")
print(df.head())

print("\nDataset Shape:", df.shape)

print("\nTarget Classes:")
print(iris.target_names)


# Step 2: Split Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# Step 3: Train Model

model = DecisionTreeClassifier(random_state=42)

model.fit(X_train, y_train)


# Step 4: Predict

predictions = model.predict(X_test)


# Step 5: Evaluate Model

accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:\n")
print(classification_report(
    y_test,
    predictions,
    target_names=iris.target_names
))

print("Confusion Matrix:\n")
print(confusion_matrix(y_test, predictions))


# Step 6: Test Custom Input

sample = [[5.1, 3.5, 1.4, 0.2]]

prediction = model.predict(sample)

print("\nPrediction for Sample Flower:")

print("Predicted Class:", iris.target_names[prediction][0])