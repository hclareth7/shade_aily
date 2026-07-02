
from langchain_community.chat_models import ChatOllama
from langchain_core.output_parsers import  JsonOutputParser, StrOutputParser
from langchain.prompts import PromptTemplate
from .utilities import load_prompt_template, get_prompt_input_variables

langchain_chat_model = ChatOllama(model="llama2:7b", temperature=0)


def get_calendar_data(input_object):
    result = _generate_ai_attempt(input_object=input_object,
                                prompt_template_file='proactive_ai/prompts/extract_calendar_data.txt',
                                format_output_parser='json'
                                )
    print(result)
    return result

def get_case_summary(input_object):
    result = _generate_ai_attempt(input_object=input_object,
                                prompt_template_file='proactive_ai/prompts/jude_case_summary.txt',
                                format_output_parser='str'
                                )
    return result

def get_shade_hint_message(input_object):
    result = _generate_ai_attempt(input_object=input_object,
                                prompt_template_file='proactive_ai/prompts/shade_hints.txt',
                                format_output_parser='str'
                                )
    return result

#private functions for utilites
def _get_output_parser(format_output_parser, prompt, llm, input_object={}):
    output_parser_obj = {
        'str': prompt | llm | StrOutputParser(),
        'json': prompt | llm | JsonOutputParser()
    }
    llm_chain = output_parser_obj[format_output_parser]
    return llm_chain.invoke(input_object)

# this name could be changed
def _generate_ai_attempt(input_object, prompt_template_file, format_output_parser):
    prompt_template = load_prompt_template(prompt_template_file)
    input_variables = get_prompt_input_variables(prompt_template)
    prompt = PromptTemplate(
        template=prompt_template, 
        input_variables=input_variables,
        )
    result = _get_output_parser(format_output_parser=format_output_parser,
                                prompt=prompt,
                                llm=langchain_chat_model,
                                input_object=input_object
                                )   
    return result