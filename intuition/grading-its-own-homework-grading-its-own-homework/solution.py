import numpy as np

def honest_score(predictions, answers, trained_on):
    # predictions: what the model guessed for each of this month's customers, 1 = comes back, 0 = doesn't (a numpy array)
    # answers: what each customer really did, 1 = came back, 0 = didn't (a numpy array)
    # trained_on: 1 where the model was trained on that customer (it saw the answer), else 0 (a numpy array)
    # return the model's score: higher is better
    predictions = np.asarray(predictions)
    answers = np.asarray(answers)
    trained_on = np.asarray(trained_on)
    if not (predictions.shape == answers.shape == trained_on.shape):
        raise ValueError("predictions, answers and trained_on must have the same shape")
    unseen = trained_on == 0
    if not unseen.any():
        raise ValueError("every customer was trained on: nothing is left to judge the model by")
    return float(np.mean(predictions[unseen] == answers[unseen]))
