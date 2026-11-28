from flask import Flask, request, jsonify
from flask_cors import CORS
from db import get_connection

app = Flask(__name__)
CORS(app)

@app.route('/predict', methods=['POST'])
def predict():

    data = request.json

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO predictions
    (age, sex, chest_pain, resting_bp, cholesterol,
    fasting_bs, resting_ecg, max_hr, exercise_angina,
    oldpeak, st_slope, prediction, result)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        data['age'],
        data['sex'],
        data['chest_pain'],
        data['resting_bp'],
        data['cholesterol'],
        data['fasting_bs'],
        data['resting_ecg'],
        data['max_hr'],
        data['exercise_angina'],
        data['oldpeak'],
        data['st_slope'],
        data['prediction'],
        data['result']
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({
        "message": "Data saved successfully",
        "status": "success"
    })

@app.route('/history', methods=['GET'])
def history():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM predictions ORDER BY id DESC")

    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(records)


if __name__ == '__main__':
    app.run(debug=True, port=5000)