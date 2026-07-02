from rhapi import utils
from rhapi.cases_service_api import CasesServiceApi
from rhapi import auth
from proactive_ai.proactive_ai import get_calendar_data

endpoints = utils.extract_endpoints()

token = auth.get_access_token()
print(f"{token}\n\n")
base_url = utils.extract_base_url()
api_cases_service = CasesServiceApi(base_url=base_url,endpoints=endpoints,api_key=token)

query_params = {
    'q': 'case_summary:"*proactive*" OR "*upgrade*" AND case_sbr:"Shift Hosted" OR "Shift Install Upgrade"',
    'fq': [
        'case_product:"OpenShift Online" OR "OpenShift Dedicated" OR "Azure Red Hat OpenShift" OR "Red Hat OpenShift Service on AWS" OR "Red Hat Managed Integrations" OR "Red Hat OpenShift Data Science" OR "Red Hat OpenShift Database Access" OR "Red Hat OpenShift AI*"',
        '-case_status:"Closed"'
    ]
}
result = api_cases_service.search_cases(query_params=query_params)['response']['docs'][8]
result = api_cases_service.fetch_case_details("03821884")
all = f"{result['id']}: {result['summary']}\n{result['description']}"


input_object = {
    "description": all,
    "format_instructions": "Return only a JSON object."
}
print(all)
data = get_calendar_data(input_object)
print(data)

