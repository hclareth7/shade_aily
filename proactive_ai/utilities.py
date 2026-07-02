###################################
######### ALL AI UTILITIES ########
###################################
import re, os

def load_prompt_template(file_path):
    abosulte = os.path.abspath(file_path)
    with open(abosulte, 'r') as file:
        return file.read()
    
def get_prompt_input_variables(prompt_template):
    pattern = r'\{(\w+)\}'
    variables = re.findall(pattern, prompt_template)
    return variables