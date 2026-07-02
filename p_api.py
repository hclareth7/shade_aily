from flask import Flask, jsonify, request
from proactive_api.operations import create_pcase_in_gcalendar, generate_pcase_summary, generate_shade_hint_message


app = Flask(__name__)

@app.route("/case/event/create/<string:case_id>", methods=['PUT'])
def create_proactive_event_in_gcalendar(case_id):
    text = request.json['text']
    print(text)
    create_pcase_in_gcalendar(case_id=case_id, client_input=text)
    
    return jsonify({'message': f'envent {case_id} created!'})

@app.route("/case/aisummary/<string:case_id>", methods=['PUT'])
def generate_case_aisummary(case_id):
    text = request.json['text']
    print(text)
    result = generate_pcase_summary(case_id=case_id,client_input=text)

    return result

@app.route("/case/hint-message/<string:case_id>", methods=['PUT'])
def generate_shade_ai_hint_message(case_id):
    text = request.json['text']
    print(text)
    result = generate_shade_hint_message(case_id=case_id,client_input=text)

    return result

if __name__ == '__main__':
    app.run(debug=True)