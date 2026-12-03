def predict_category(model, text):

    prediction = model.predict([text])[0]

    return str(prediction)