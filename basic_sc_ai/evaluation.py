from sklearn.metrics import classification_report, confusion_matrix

def evaluate(y_true, predictions):
    print("\nCONFUSION MATRIX:\n")
    print(confusion_matrix(y_true, predictions))

    print("\nCLASSIFICATION REPORT:\n")
    print(classification_report(y_true, predictions))