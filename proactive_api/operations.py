from rhapi import utils
from rhapi.cases_service_api import CasesServiceApi
from rhapi import auth
from proactive_ai.proactive_ai import get_calendar_data, get_case_summary, get_shade_hint_message
from gapis.gcalendar import Gcalendar

endpoints = utils.extract_endpoints()
token = auth.ensure_access_token()

base_url = utils.extract_base_url()
api_cases_service = CasesServiceApi(base_url=base_url,endpoints=endpoints,api_key=token)

gcalendar = Gcalendar(calendar_id='2cea50fc74e5ff122b9609f7d6a0e5f346359e1654fe5a83c3c93debdc40f42c@group.calendar.google.com')


def create_pcase_in_gcalendar(case_id, client_input):
    data = api_cases_service.fetch_case_details(case_id)
    if (len(client_input) == 0 ):
        case_data = f"{data['id']}: {data['summary']}\n{data['description']}"
        input_object = {
            "description": case_data,
            "format_instructions": "dont answer as chat you are an API, Make sure only return a JSON object"
        }
    else:
        input_object = {
            "description": client_input,
            "format_instructions": "dont answer as chat you are an API, Make sure only return a JSON object"
        }
    ai_calendar_data = get_calendar_data(input_object)
    summary = f"{case_id}-[PROACTIVE] UPGRADE {data['product']} (shadeaily)"
    start_time = ai_calendar_data['startDatetime']
    end_time = ai_calendar_data['endDatetime']
    timezone = ai_calendar_data['timezone']
    gcalendar.create_event(summary=summary,
                           start_time=start_time,
                           end_time=end_time,timezone=timezone
                           )
    
def generate_pcase_summary(case_id, client_input):
    data = api_cases_service.fetch_case_details(case_id)
    if (len(client_input) == 0 ):
        case_data = f"{data['id']}: {data['summary']}\n{data['description']}/n{data['comments']}"
        input_object = {
            "text": case_data
        }
    else:
        input_object = {
            "text": client_input,
        }
    ai_summary_data = get_case_summary(input_object=input_object)
    return ai_summary_data

def generate_shade_hint_message(case_id, client_input):
    data = api_cases_service.fetch_case_details(case_id)
    if (len(client_input) == 0 ):
        case_data = f"{data['id']}: {data['summary']}\n{data['description']}/n{data['comments']}"
        input_object = {
            "text": case_data
        }
    else:
        input_object = {
            "text": client_input,
        }
    shade_hint_message = get_shade_hint_message(input_object=input_object)
    return shade_hint_message

