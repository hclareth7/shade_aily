from langchain_community.chat_models import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain.prompts import PromptTemplate

# Define el prompt para extraer los datos necesarios
prompt_template = """
Extract the startDatetime, endDatetime, and timezone from the following support case description:

Description: {description}

Output format in {format}:
startDatetime: <startDatetime>
endDatetime: <endDatetime>
timezone: <timezone>

"""

# Crear la plantilla de prompt
prompt = PromptTemplate(template=prompt_template, input_variables=["description","format"])

# Inicializa el LLM (Asegúrate de tener configurada tu API key de Ollama)
llm = ChatOllama(model="llama3:8b", temperature=0)

# Crear la cadena de LangChain
llm_chain = prompt | llm | StrOutputParser()

# Descripción del caso de soporte
description = """
Question: When was the latest failure?
Answer: Not sure, use current time

Question: Is the issue related to system components or an application workload?
Answer: System

Question: Please provide any relevant error messages you may have.
Answer:

Question: Upgrade failure description
Answer: we are planning upgrade the vssaccparo001 ARO cluster from 4.12.25 to 4.13.40 version on 6/17/2024 in offshore window. We need both Microsoft and redhat support. please engage with redhat by creating support case.

<Start:Agent_Additional_Properties_Do_Not_Edit>
Customer answers to additional questions for Azure RedHat OpenShift:
When was the latest failure? - 2024-06-12T09:58:00.110Z;
Is the issue related to system components or an application workload? - System;
Please provide any relevant error messages you may have. - ;
Upgrade failure description - we are planning upgrade the vssaccparo001 ARO cluster from 4.12.25 to 4.13.40 version on 6/17/2024 in offshore window. We need both Microsoft and redhat support. please engage with redhat by creating support case.
;

- ProblemStartTime: 06/12/2024 09:58:00
- Cloud: Azure
- AzureProductSubscriptionID: 363a7838-87e8-4c94-8138-32fae8d75929
- AzureProductSubscriptionName: ES-ACCP
- Tenant Id: e3054106-a46a-4dc0-b86d-2ba84a24cdc4
- Object Id: a9bdc8f4-d762-462f-abc7-bda7af3d9d85
- SubscriptionType: UnifiedEnterprise
- RequestTypeId: AZURE_TECHNICAL
- SupportPlanDisplayName: Premier with Azure Rapid response
- AzureCaseFriendlyName: b701b8d6-7ab47adb-a51be88a-7721-4644-b711-3401f37db0b7
- GrantPermission: True
- ShareMemoryDump: False
- HDInsightConsent: False
- DatabricksConsent: False

- ResourceUri: /subscriptions/363a7838-87e8-4c94-8138-32fae8d75929/resourceGroups/vss-rg-zue1-accp-aro-001/providers/Microsoft.RedHatOpenShift/OpenShiftClusters/vssaccparo001

**Note: See External Reference in Admin Tab for full details.

<End:Agent_Additional_Properties_Do_Not_Edit>
"""
format = "json"
# Ejecutar la cadena para obtener los resultados
print(result)

